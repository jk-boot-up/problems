package com.jk.explore.problems.leetcode.p1639.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class WaysToFormTargetTest {

    private final WaysToFormTarget solution = new WaysToFormTarget();

    @Test
    void examples() {
        assertEquals(6, solution.numWays(new String[]{"acca","bbbb","caca"}, "aba"));
        assertEquals(4, solution.numWays(new String[]{"abba","baab"}, "bab"));
        assertEquals(1, solution.numWays(new String[]{"abcd"}, "abcd"));
        assertEquals(0, solution.numWays(new String[]{"ab"}, "abc"));
    }
}
