package com.jk.explore.problems.leetcode.p1839.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class LongestVowelsInOrderTest {

    private final LongestVowelsInOrder solution = new LongestVowelsInOrder();

    @Test
    void examples() {
        assertEquals(13, solution.longestBeautifulSubstring("aeiaaioaaaaeiiiiouuuooaauuaeiu"));
        assertEquals(5, solution.longestBeautifulSubstring("aeeeiiiioooauuuaeiou"));
        assertEquals(0, solution.longestBeautifulSubstring("a"));
        assertEquals(0, solution.longestBeautifulSubstring("eiou"));
    }
}
