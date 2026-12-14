package main

import "core:math"
import "core:strconv"
import "core:strings"
import "core:fmt"
import "core:bufio"
import "core:io"
import "core:os"

min_tri_num :: proc(n: int) -> int {
	// x * (x + 1) / 2 = n
	// x^2 + x - 2n = 0
	// x = -1 +- sqrt(1 + 8n) / 2

	return int(math.ceil((math.sqrt(f64(1 + 8 * n)) - 1) / 2))
}

get_char_at :: proc(seed: string, i: int) -> u8 {
	// fmt.printfln("get_char_at %v", i)

	if i < len(seed) {
		return seed[i]
	}

	tri_num := min_tri_num(i - len(seed) + 1)

	// fmt.printfln("tri_num %v %v", tri_num, tri_num * (tri_num + 1) / 2)
	

	substr_i := (tri_num-1) - (len(seed) - 1 + tri_num * (tri_num + 1) / 2 - i)
	// fmt.printfln("substr i %v", substr_i)
	
	return get_char_at(seed, tri_num-1 + (tri_num - substr_i - 1))
}

gen_pswd :: proc(seed: string, start, length: int) -> string {
	// curr_len := len(seed)
	// i := 1

	// for curr_len < start + length {
	// 	curr_len += i
	// 	i += 1
	// }
	//
	// fmt.printfln("%v %v", i, curr_len)

	b := strings.Builder{}
	strings.builder_init(&b, length)

	for pos := start; pos < start + length; pos += 1 {
		ch := get_char_at(seed, pos-1)

		// fmt.printfln("%c", ch)
		strings.write_byte(&b, ch)
	}

	return strings.to_string(b)
}

main :: proc() {
	r := io.to_reader(os.to_stream(os.stdin))

	sc := bufio.Scanner{}
	bufio.scanner_init(&sc, r, context.temp_allocator) 

	bufio.scan(&sc)
	line := bufio.scanner_text(&sc)
	strs := strings.split(line, " ")

	seed := strings.clone(strs[1])


	bufio.scan(&sc)
	line = bufio.scanner_text(&sc)
	strs = strings.split(line, " ")

	start, err := strconv.parse_int(strs[2])


	bufio.scan(&sc)
	line = bufio.scanner_text(&sc)
	strs = strings.split(line, " ")

	length, err2 := strconv.parse_int(strs[2])


	free_all(context.temp_allocator)


	fmt.printfln("%q %d %d", seed, start, length)

	pswd1 := gen_pswd(seed, start, length)
	fmt.printfln("part 1: %v", pswd1)

	pswd2 := gen_pswd(seed, 100000000000000 + start, length)
	fmt.printfln("part 2: %v", pswd2)

	// fmt.printfln("%c", get_char_at(seed, 5))
	// fmt.printfln("%c", get_char_at(seed, 6))
	// fmt.printfln("%c", get_char_at(seed, 7))
	// fmt.printfln("%c", get_char_at(seed, 8))
	// fmt.printfln("%c", get_char_at(seed, 9))
	// fmt.printfln("%c", get_char_at(seed, 10))
}
