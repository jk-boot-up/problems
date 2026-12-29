package com.jk.explore.problems.leetcode.p0686.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class RepeatedStringMatchTest {

    private final RepeatedStringMatch solution = new RepeatedStringMatch();

    @Test
    void examples() {
        assertEquals(3, solution.repeatedStringMatch("abcd", "cdabcdab"));
        assertEquals(2, solution.repeatedStringMatch("a", "aa"));
        assertEquals(-1, solution.repeatedStringMatch("abc", "wxyz"));
        assertEquals(4, solution.repeatedStringMatch("abc", "cabcabca"));
        assertEquals(1, solution.repeatedStringMatch("abc", "b"));
        assertEquals(-1, solution.repeatedStringMatch("aaab", "bb"));
    }
}
