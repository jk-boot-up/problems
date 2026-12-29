package com.jk.explore.problems.leetcode.p3336.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class EqualGcdSubsequencesTest {

    private final EqualGcdSubsequences solution = new EqualGcdSubsequences();

    @Test
    void examples() {
        assertEquals(10, solution.subsequencePairCount(new int[]{1, 2, 3, 4}));
        assertEquals(2, solution.subsequencePairCount(new int[]{10, 20, 30}));
        assertEquals(50, solution.subsequencePairCount(new int[]{1, 1, 1, 1}));
        assertEquals(0, solution.subsequencePairCount(new int[]{7}));
    }
}
