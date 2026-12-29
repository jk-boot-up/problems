package com.jk.explore.problems.leetcode.p2785.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class SortVowelsTest {

    private final SortVowels solution = new SortVowels();

    @Test
    void examples() {
        assertEquals("lEOtcede", solution.sortVowels("lEetcOde"));
        assertEquals("lYmpH", solution.sortVowels("lYmpH"));
        assertEquals("Aaeu", solution.sortVowels("uaeA"));
    }
}
