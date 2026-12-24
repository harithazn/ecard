package main

import "strconv"

// gate decides which page may write farms. Every opening of the page has a number, and each page says "open" with its number first.
// A second "open" under one number means that the page was loaded again: its copy of the farms is as old as that number.
// It may not write any more, and has to be opened under a new number with the farms as they are on the disk.
type gate struct {
	number        int64
	opened, stale bool
}

func (g *gate) next() string {
	g.number++
	g.opened, g.stale = false, false
	return strconv.FormatInt(g.number, 10)
}

func (g *gate) hello(number string) (again bool) {
	if number != strconv.FormatInt(g.number, 10) {
		return false // a page that is already being replaced
	}
	again = g.opened
	g.opened, g.stale = true, g.stale || again
	return again
}

func (g *gate) mayWrite(number string) bool {
	return g.opened && !g.stale && number == strconv.FormatInt(g.number, 10)
}
