package com.jk.explore.problems.leetcode.p1081.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class SmallestDistinctSubsequenceTest {

    private final SmallestDistinctSubsequence solution = new SmallestDistinctSubsequence();

    @Test
    void examples() {
        assertEquals("abc", solution.smallestSubsequence("bcabc"));
        assertEquals("acdb", solution.smallestSubsequence("cbacdcbc"));
        assertEquals("letcod", solution.smallestSubsequence("leetcode"));
        assertEquals("z", solution.smallestSubsequence("zzz"));
    }
}
