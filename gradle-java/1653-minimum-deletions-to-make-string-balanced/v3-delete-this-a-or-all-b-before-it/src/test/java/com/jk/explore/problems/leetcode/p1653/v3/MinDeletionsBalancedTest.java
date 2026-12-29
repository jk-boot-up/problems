package com.jk.explore.problems.leetcode.p1653.v3;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class MinDeletionsBalancedTest {

    private final MinDeletionsBalanced solution = new MinDeletionsBalanced();

    @Test
    void examples() {
        assertEquals(2, solution.minimumDeletions("aababbab"));
        assertEquals(2, solution.minimumDeletions("bbaaaaabb"));
        assertEquals(0, solution.minimumDeletions("aabb"));
        assertEquals(1, solution.minimumDeletions("ba"));
    }
}
