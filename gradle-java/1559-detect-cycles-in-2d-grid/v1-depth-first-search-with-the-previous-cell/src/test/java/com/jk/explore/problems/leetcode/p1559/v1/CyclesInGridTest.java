package com.jk.explore.problems.leetcode.p1559.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class CyclesInGridTest {

    private final CyclesInGrid solution = new CyclesInGrid();

    private boolean solve(String... rows) {
        char[][] g = new char[rows.length][];
        for (int i = 0; i < g.length; i++) g[i] = rows[i].toCharArray();
        return solution.containsCycle(g);
    }

    @Test
    void examples() {
        assertTrue(solve("aaaa", "abba", "abba", "aaaa"));
        assertTrue(solve("ccca", "cdcc", "ccec", "fccc"));
        assertFalse(solve("abb", "bzb", "bba"));
        assertFalse(solve("aaa"));
    }
}
