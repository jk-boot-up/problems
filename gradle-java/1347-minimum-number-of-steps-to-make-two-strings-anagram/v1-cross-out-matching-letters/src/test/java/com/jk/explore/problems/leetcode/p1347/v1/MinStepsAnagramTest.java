package com.jk.explore.problems.leetcode.p1347.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class MinStepsAnagramTest {

    private final MinStepsAnagram solution = new MinStepsAnagram();

    @Test
    void examples() {
        assertEquals(1, solution.minSteps("bab", "aba"));
        assertEquals(5, solution.minSteps("leetcode", "practice"));
        assertEquals(0, solution.minSteps("anagram", "mangaar"));
        assertEquals(2, solution.minSteps("aa", "bb"));
    }
}
