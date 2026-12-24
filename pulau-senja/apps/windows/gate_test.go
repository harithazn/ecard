package main

import "testing"

// go test gate.go gate_test.go
func TestGate(t *testing.T) {
	g := gate{number: 41}
	a := g.next()
	if g.mayWrite(a) {
		t.Fatal("wrote before it said hello")
	}
	if g.hello(a) || !g.mayWrite(a) {
		t.Fatal("the first page must be able to write")
	}
	if !g.hello(a) || g.mayWrite(a) {
		t.Fatal("a page that was loaded again must not write")
	}
	if !g.hello(a) || g.mayWrite(a) {
		t.Fatal("nor when it is loaded a third time")
	}
	b := g.next()
	if a == b || g.hello(a) || g.mayWrite(a) {
		t.Fatal("the old page must not write while the new one opens")
	}
	if g.hello(b) || !g.mayWrite(b) || g.mayWrite(a) || g.mayWrite("") {
		t.Fatal("only the new page may write")
	}
}
