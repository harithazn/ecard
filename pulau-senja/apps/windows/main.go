//go:build windows

// Banana Creek for Windows: one window, one page. The game page is inside this file; Windows' own WebView2 part draws it.
// Farms are kept as plain files in %APPDATA%\Banana Creek\saves. Nothing here talks to the internet.
package main

import (
	"bytes"
	_ "embed"
	"encoding/json"
	"fmt"
	"os"
	"path/filepath"
	"regexp"
	"runtime"
	"strings"
	"syscall"
	"time"
	"unsafe"

	"github.com/wailsapp/go-webview2/pkg/edge"
	"github.com/wailsapp/go-webview2/webviewloader"
	"golang.org/x/sys/windows"
)

//go:embed game.html
var page []byte

var (
	u32, k32, gdi, shell                                                 = windows.NewLazySystemDLL("user32.dll"), windows.NewLazySystemDLL("kernel32.dll"), windows.NewLazySystemDLL("gdi32.dll"), windows.NewLazySystemDLL("shell32.dll")
	registerClass, createWindow, defProc, getMessage                     = u32.NewProc("RegisterClassExW"), u32.NewProc("CreateWindowExW"), u32.NewProc("DefWindowProcW"), u32.NewProc("GetMessageW")
	translate, dispatch, postQuit, destroy, showWin                      = u32.NewProc("TranslateMessage"), u32.NewProc("DispatchMessageW"), u32.NewProc("PostQuitMessage"), u32.NewProc("DestroyWindow"), u32.NewProc("ShowWindow")
	setPos, getRect, monFrom, monInfo, setTimer, post                    = u32.NewProc("SetWindowPos"), u32.NewProc("GetWindowRect"), u32.NewProc("MonitorFromWindow"), u32.NewProc("GetMonitorInfoW"), u32.NewProc("SetTimer"), u32.NewProc("PostMessageW")
	getLong, setLong, loadImage, loadCursor, msgBox, findWin, foreground = u32.NewProc("GetWindowLongW"), u32.NewProc("SetWindowLongW"), u32.NewProc("LoadImageW"), u32.NewProc("LoadCursorW"), u32.NewProc("MessageBoxW"), u32.NewProc("FindWindowW"), u32.NewProc("SetForegroundWindow")
	isIconic, getZoomed, dpiForSystem, solidBrush, moduleHandle, exec    = u32.NewProc("IsIconic"), u32.NewProc("IsZoomed"), u32.NewProc("GetDpiForSystem"), gdi.NewProc("CreateSolidBrush"), k32.NewProc("GetModuleHandleW"), shell.NewProc("ShellExecuteW")
)

type rect struct{ L, T, R, B int32 }
type wndClass struct {
	Size, Style              uint32
	Proc                     uintptr
	ClsExtra, WndExtra       int32
	Inst, Icon, Cursor, Back uintptr
	Menu, Name               *uint16
	IconSm                   uintptr
}
type message struct {
	Wnd     uintptr
	Message uint32
	W, L    uintptr
	Time    uint32
	X, Y    int32
	Private uint32
}

const className, title = "BananaCreekWindow", "Banana Creek"
const wmQuit, wmAgain = 0x8001, 0x8002

var (
	hwnd, back   uintptr
	web          *edge.Chromium
	ready        bool
	full, zoomed bool
	was          rect
	closing      bool
	saveDir      string
	address      string
	opened       = time.Now().Unix()
	keyOK        = regexp.MustCompile(`^[a-z0-9_]{1,40}$`)
)

func w16(s string) uintptr { p, _ := windows.UTF16PtrFromString(s); return uintptr(unsafe.Pointer(p)) }
func say(text string)      { msgBox.Call(hwnd, w16(text), w16(title), 0x40) }

func dir(env, fallback string) string {
	d := os.Getenv(env)
	if d == "" {
		d = filepath.Join(os.Getenv("USERPROFILE"), fallback)
	}
	return filepath.Join(d, title)
}

// a save is written beside the old one and only then takes its place, so a power cut cannot leave half a farm
func put(key, text string) error {
	if !keyOK.MatchString(key) {
		return os.ErrInvalid
	}
	at := filepath.Join(saveDir, key+".json")
	f, err := os.Create(at + ".new")
	if err != nil {
		return err
	}
	_, err = f.WriteString(text)
	if err == nil {
		err = f.Sync()
	}
	if e := f.Close(); err == nil {
		err = e
	}
	if err != nil {
		return err
	}
	return os.Rename(at+".new", at)
}
func del(key string) {
	if keyOK.MatchString(key) {
		os.Remove(filepath.Join(saveDir, key+".json"))
	}
}
func saves() map[string]string {
	all := map[string]string{}
	list, _ := filepath.Glob(filepath.Join(saveDir, "*.json"))
	for _, f := range list {
		k := strings.TrimSuffix(filepath.Base(f), ".json")
		if b, err := os.ReadFile(f); err == nil && keyOK.MatchString(k) {
			all[k] = string(b)
		}
	}
	return all
}

// Opens the page with what it sees as window.BananaApp. Reads are answered from memory, writes come back here as messages.
// Every opening has its own number in the address. If the page is ever loaded twice under one number, its memory is old:
// it may not write, and asks to be opened again with the farms as they are on the disk now.
func open() {
	opened++
	id := fmt.Sprint(opened)
	store, _ := json.Marshal(saves())
	web.Init(`(()=>{if(window.top!==window||location.search!=='?` + id + `')return;const store=` + string(store) + `,old=sessionStorage.opened==='` + id + `',tell=(...m)=>window.chrome.webview.postMessage(JSON.stringify(m));sessionStorage.opened='` + id + `';
window.BananaApp={kind:()=>'windows',get:k=>k in store?store[k]:null,put:(k,v)=>{store[k]=String(v);if(!old)tell('put',k,store[k]);return true},del:k=>{delete store[k];if(!old)tell('del',k)},full:on=>tell('full',on?'1':''),quit:()=>tell('quit')};if(old)tell('again');})()`)
	web.Navigate(address + "?" + id)
}

func heard(text string, _ *edge.ICoreWebView2, _ *edge.ICoreWebView2WebMessageReceivedEventArgs) {
	var m []string
	if json.Unmarshal([]byte(text), &m) != nil || len(m) == 0 {
		return
	}
	switch {
	case m[0] == "put" && len(m) == 3:
		if err := put(m[1], m[2]); err != nil {
			say("Your farm could not be saved in\n" + saveDir + "\n\n" + err.Error())
		}
	case m[0] == "del" && len(m) == 2:
		del(m[1])
	case m[0] == "full" && len(m) == 2:
		setFull(m[1] == "1")
	case m[0] == "again":
		post.Call(hwnd, wmAgain, 0, 0)
	case m[0] == "quit": // not from in here: the page's own message has to finish first
		post.Call(hwnd, wmQuit, 0, 0)
	}
}

func setFull(on bool) {
	if on == full {
		return
	}
	full = on
	style, _, _ := getLong.Call(hwnd, ^uintptr(15)) // GWL_STYLE
	if on {
		z, _, _ := getZoomed.Call(hwnd)
		zoomed = z != 0
		getRect.Call(hwnd, uintptr(unsafe.Pointer(&was)))
		var mi struct {
			Size      uint32
			Mon, Work rect
			Flags     uint32
		}
		mi.Size = uint32(unsafe.Sizeof(mi))
		mon, _, _ := monFrom.Call(hwnd, 2)
		monInfo.Call(mon, uintptr(unsafe.Pointer(&mi)))
		setLong.Call(hwnd, ^uintptr(15), style&^0xCF0000)
		setPos.Call(hwnd, 0, uintptr(mi.Mon.L), uintptr(mi.Mon.T), uintptr(mi.Mon.R-mi.Mon.L), uintptr(mi.Mon.B-mi.Mon.T), 0x24)
		return
	}
	setLong.Call(hwnd, ^uintptr(15), style|0xCF0000)
	setPos.Call(hwnd, 0, uintptr(was.L), uintptr(was.T), uintptr(was.R-was.L), uintptr(was.B-was.T), 0x24)
	if zoomed {
		showWin.Call(hwnd, 3)
	}
}

// a minimised window cannot take the keys; that is no reason to stop
func focus() {
	if c := web; ready && c.GetController() != nil {
		c.GetController().MoveFocus(edge.COREWEBVIEW2_MOVE_FOCUS_REASON_PROGRAMMATIC)
	}
}

func proc(h, msg, w, l uintptr) uintptr {
	switch msg {
	case 0x0005: // WM_SIZE
		if ready {
			if w == 1 {
				web.Hide()
			} else {
				web.Show()
				web.Resize()
			}
		}
		return 0
	case 0x0003: // WM_MOVE
		if ready {
			web.NotifyParentWindowPositionChanged()
		}
	case 0x0007: // WM_SETFOCUS
		focus()
	case 0x02E0: // WM_DPICHANGED: moved to a screen with another scale
		if r := (*rect)(unsafe.Pointer(l)); !full {
			setPos.Call(h, 0, uintptr(r.L), uintptr(r.T), uintptr(r.R-r.L), uintptr(r.B-r.T), 0x14)
		}
		return 0
	case wmAgain:
		open()
		return 0
	case wmQuit:
		destroy.Call(h)
		return 0
	case 0x0010: // WM_CLOSE: let the game write the farm first
		if ready && !closing {
			closing = true
			web.Eval("try{bananaLeave()}finally{BananaApp.quit()}")
			setTimer.Call(h, 1, 1500, 0)
			return 0
		}
		destroy.Call(h)
		return 0
	case 0x0113: // WM_TIMER: the page did not answer
		if w == 1 {
			destroy.Call(h)
		}
		return 0
	case 0x0002: // WM_DESTROY
		closing = true
		if web != nil {
			web.ShuttingDown()
		}
		postQuit.Call(0)
		return 0
	}
	r, _, _ := defProc.Call(h, msg, w, l)
	return r
}

// a PC without the WebView2 part (rare: Windows 11 and an updated Windows 10 have it) still gets the game, in its own browser
func inBrowser(file string) {
	exec.Call(0, w16("open"), w16(file), 0, 0, 1)
}

func main() {
	runtime.LockOSThread()
	one, err := windows.CreateMutex(nil, false, (*uint16)(unsafe.Pointer(w16("BananaCreekGame"))))
	if err == windows.ERROR_ALREADY_EXISTS { // already open: bring that window to the front, two would write over each other's farm
		if h, _, _ := findWin.Call(w16(className), 0); h != 0 {
			if m, _, _ := isIconic.Call(h); m != 0 {
				showWin.Call(h, 9)
			}
			foreground.Call(h)
		}
		return
	}
	defer windows.CloseHandle(one)
	saveDir = filepath.Join(dir("APPDATA", `AppData\Roaming`), "saves")
	local := dir("LOCALAPPDATA", `AppData\Local`)
	for _, d := range []string{saveDir, local} {
		if err := os.MkdirAll(d, 0o755); err != nil {
			say("Banana Creek cannot make its folder.\n\n" + err.Error())
			return
		}
	}
	file := filepath.Join(local, "Banana Creek.html")
	if old, err := os.ReadFile(file); err != nil || !bytes.Equal(old, page) {
		if err := os.WriteFile(file, page, 0o644); err != nil {
			say("Banana Creek cannot unpack itself.\n\n" + err.Error())
			return
		}
	}
	if v, err := webviewloader.GetAvailableCoreWebView2BrowserVersionString(""); err != nil || v == "" {
		say("This PC has no \"WebView2\" part, which draws the game window. The game opens in your web browser instead.\n\nTo get the real window, install \"Microsoft Edge WebView2 Runtime\" from Microsoft and start the game again.")
		inBrowser(file)
		return
	}
	inst, _, _ := moduleHandle.Call(0)
	icon, _, _ := loadImage.Call(inst, 1, 1, 0, 0, 0x8040)
	cursor, _, _ := loadCursor.Call(0, 32512)
	back, _, _ = solidBrush.Call(0x201C2A)
	wc := wndClass{Proc: syscall.NewCallback(proc), Inst: inst, Icon: icon, IconSm: icon, Cursor: cursor, Back: back, Name: (*uint16)(unsafe.Pointer(w16(className)))}
	wc.Size = uint32(unsafe.Sizeof(wc))
	registerClass.Call(uintptr(unsafe.Pointer(&wc)))
	scale := 96
	if dpiForSystem.Find() == nil {
		d, _, _ := dpiForSystem.Call()
		scale = int(d)
	}
	hwnd, _, _ = createWindow.Call(0, w16(className), w16(title), 0xCF0000, 0x80000000, 0x80000000, uintptr(1280*scale/96), uintptr(760*scale/96), 0, 0, inst, 0)
	showWin.Call(hwnd, 5)
	web = edge.NewChromium()
	web.DataPath = filepath.Join(local, "window")
	web.AdditionalBrowserArgs = []string{"--autoplay-policy=no-user-gesture-required", "--disable-background-networking", "--disable-component-update", "--disable-pinch"}
	web.MessageCallback = heard
	web.ProcessFailedCallback = func(_ *edge.ICoreWebView2, a *edge.ICoreWebView2ProcessFailedEventArgs) {
		if k, err := a.GetProcessFailedKind(); err == nil && k == edge.COREWEBVIEW2_PROCESS_FAILED_KIND_RENDER_PROCESS_EXITED {
			post.Call(hwnd, wmAgain, 0, 0) // Windows took the page away, for example when memory ran out
		}
	}
	web.SetErrorCallback(func(err error) { // the program ends after this
		os.WriteFile(filepath.Join(local, "last-error.txt"), []byte(time.Now().Format(time.RFC3339)+" "+err.Error()+"\r\n"), 0o644)
		if closing {
			return
		}
		if ready {
			say("Banana Creek has to close. Your farm is saved as it was the last time you slept or saved. Please start the game again.\n\n" + err.Error())
			return
		}
		say("The game window could not be opened, so the game opens in your web browser instead.\n\n" + err.Error())
		inBrowser(file)
	})
	web.SetPermission(edge.CoreWebView2PermissionKindClipboardRead, edge.CoreWebView2PermissionStateAllow)
	if !web.Embed(hwnd) {
		return
	}
	web.SetBackgroundColour(42, 28, 32, 255)
	if s, err := web.GetSettings(); err == nil {
		s.PutAreDevToolsEnabled(false)
		s.PutIsStatusBarEnabled(false)
		s.PutIsZoomControlEnabled(false)
	}
	address = "file:///" + strings.NewReplacer(`\`, "/", " ", "%20", "#", "%23", "%", "%25", "?", "%3F").Replace(file)
	ready = true
	web.Resize()
	open()
	focus()
	var m message
	for {
		r, _, _ := getMessage.Call(uintptr(unsafe.Pointer(&m)), 0, 0, 0)
		if int32(r) <= 0 {
			break
		}
		translate.Call(uintptr(unsafe.Pointer(&m)))
		dispatch.Call(uintptr(unsafe.Pointer(&m)))
	}
	time.Sleep(100 * time.Millisecond)
}
