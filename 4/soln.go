package main

import (
	"bufio"
	"fmt"
	"os"
	"strings"
)

func main() {
	sc := bufio.NewScanner(os.Stdin)

	concat := strings.Builder{}

	instrSum := 0
	for sc.Scan() {
		line := sc.Text()

		concat.WriteString(line)

		l, seq := minInstrLen(line)
		instrSum += l

		fmt.Printf("%20q\t%d\t%q\n", line, l, seq)
	}

	fmt.Printf("part 1: %d\n", instrSum)


	l, seq := minInstrLen(concat.String())
	fmt.Printf("part 2: %d\t%q\n", l, seq)
}

func minInstrLen(barcode string) (int, string) {
	for l := 1; l <= len(barcode); l += 1 {
		seq := make([]rune, l)
		for i := 0; i < len(seq); i += 1 {
			seq[i] = '?'
		}

		possible := true
		for pos, ch := range barcode {
			if ch == '?' {
				continue
			}


			seqPos := pos % l

			if seq[seqPos] == '?' {
				seq[seqPos] = ch
			} else if seq[seqPos] != ch {
				possible = false
				break
			}
		}

		if possible {
			return l, string(seq)
		}
	}

	return len(barcode), barcode
}
