package com.jk.explore.problems.leetcode.p3090.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class MaxLengthTwoOccurrencesTest {

    private final MaxLengthTwoOccurrences solution = new MaxLengthTwoOccurrences();

    @Test
    void examples() {
        assertEquals(4, solution.maximumLengthSubstring("bcbbbcba"));
        assertEquals(2, solution.maximumLengthSubstring("aaaa"));
        assertEquals(6, solution.maximumLengthSubstring("abcabc"));
    }
}
