package main

import "core:strconv"
import "core:strings"
import "core:io"
import "core:os"
import "core:text/regex"
import "core:fmt"

Coord :: struct {
	x, y: int,
}

Instr :: union {
	At,
	From,
	Between,
}

At :: struct {
	pos: Coord,
}

From :: struct {
	from: string,
	offset: Coord,
}

Between :: struct {
	a, b: string,
}


find_pos_cached :: proc(label: string, instrs: map[string]Instr, pos_cache: ^map[string]Coord) -> (Coord, bool) {
	if pos, ok := pos_cache[label]; ok {
		return pos, true
	}

	pos, ok := find_pos(label, instrs)
	if !ok {
		return {}, false
	}

	pos_cache[label] = pos
	return pos, true
}

find_pos :: proc(label: string, instrs: map[string]Instr) -> (Coord, bool) {
	fmt.printfln("find_pos: %v", label)

	instr, ok := instrs[label]
	if !ok {
		// panic("no instr found")
		return {}, false
	}

	switch v in instr {
	case At:
		return v.pos, true

	case From:
		from_pos, ok := find_pos(v.from, instrs)
		if !ok {
			return {}, false
		}

		return Coord{ x = from_pos.x + v.offset.x, y = from_pos.y + v.offset.y }, true

	case Between:
		a, ok := find_pos(v.a, instrs)
		if !ok {
			return {}, false
		}

		b, ok2 := find_pos(v.b, instrs)
		if !ok2 {
			return {}, false
		}

		return Coord{ x = (a.x + b.x) / 2, y = (a.y + b.y) / 2 }, true
	}

	return {}, false
}



main :: proc() {
	is_at, err1 := regex.create(`(\w+) is at (\d+),(\d+)`)
	if err1 != nil {
		panic("err creating regex")
	}

	is_from, err2 := regex.create(`(\w+) is ([+-]\d+),([+-]\d+) from (\w+)`)
	if err2 != nil {
		panic("err creating regex")
	}

	is_between, err3 := regex.create(`(\w+) is between (\w+) and (\w+)`)
	if err3 != nil {
		panic("err creating regex")
	}

	data, err4 := os.read_entire_file(os.stdin, context.allocator)
	if err4 != nil {
		fmt.printfln("err reading stdin %v", err4)
	}


	// fmt.printfln("data: %q", data)

	instrs := map[string]Instr{}

	d_str := transmute(string)data
	line, ok := strings.split_lines_iterator(&d_str)
	for ok {
		// fmt.printfln("%q", line)

		// if instr, found := instrs[name]; found {
		//
		// }

		if capture, success := regex.match(is_at, line, context.temp_allocator); success {
			name := capture.groups[1]

			x, _ := strconv.parse_int(capture.groups[2])
			y, _ := strconv.parse_int(capture.groups[3])

			instrs[name] = At{
				pos = Coord{ x = x, y = y }
			}
		} else if capture, success := regex.match(is_from, line, context.temp_allocator); success {
			name := capture.groups[1]

			x, _ := strconv.parse_int(capture.groups[2])
			y, _ := strconv.parse_int(capture.groups[3])

			from := capture.groups[4]

			instrs[name] = From{
				from = from,
				offset = Coord{ x = x, y = y }
			}
		} else if capture, success := regex.match(is_between, line, context.temp_allocator); success {
			name := capture.groups[1]

			a := capture.groups[2]
			b := capture.groups[3]

			instrs[name] = Between{
				a = a, b = b
			}
		}

		free_all(context.temp_allocator)

		line, ok = strings.split_lines_iterator(&d_str)
	}

	// fmt.printfln("%#v", instrs)
	// fmt.printfln("%v %v", find_pos("SHOVEL", instrs))
	fmt.printfln("%v %v", find_pos("X", instrs))
	fmt.printfln("%v %v", find_pos("T", instrs))
	fmt.printfln("%v %v", find_pos("TC", instrs))
	fmt.printfln("%v %v", find_pos("TCW", instrs))
	fmt.printfln("%v %v", find_pos("TCWK", instrs))
	fmt.printfln("%v %v", find_pos("TCMWK", instrs))
	fmt.printfln("%v %v", find_pos("TCMWKP", instrs))

	// pos_cache := map[string]Coord{}
	//
	// min_x, min_y, max_x, max_y := 99999, 99999, 0, 0
	// for label in instrs {
	// 	pos, ok := find_pos_cached(label, instrs, &pos_cache)
	// 	if !ok {
	// 		continue
	// 	}
	//
	// 	min_x = min(min_x, pos.x)
	// 	min_y = min(min_y, pos.y)
	//
	// 	max_x = max(max_x, pos.x)
	// 	max_y = max(max_y, pos.y)
	// }
	//
	// fmt.println(min_x, min_y)
	// fmt.println(max_x, max_y)
	//
	// fmt.printfln("%#v", pos_cache)
}
