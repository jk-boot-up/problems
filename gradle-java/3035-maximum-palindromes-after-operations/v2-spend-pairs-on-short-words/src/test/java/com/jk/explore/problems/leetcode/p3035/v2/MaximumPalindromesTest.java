package com.jk.explore.problems.leetcode.p3035.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class MaximumPalindromesTest {

    private final MaximumPalindromes solution = new MaximumPalindromes();

    @Test
    void examples() {
        assertEquals(3, solution.maxPalindromesAfterOperations(new String[]{"abbb","ba","aa"}));
        assertEquals(2, solution.maxPalindromesAfterOperations(new String[]{"abc","ab"}));
        assertEquals(1, solution.maxPalindromesAfterOperations(new String[]{"cd","ef","a"}));
        assertEquals(0, solution.maxPalindromesAfterOperations(new String[]{"ab"}));
    }
}
