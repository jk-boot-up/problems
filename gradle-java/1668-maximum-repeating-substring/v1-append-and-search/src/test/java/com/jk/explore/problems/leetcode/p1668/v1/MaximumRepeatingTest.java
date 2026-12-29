package com.jk.explore.problems.leetcode.p1668.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class MaximumRepeatingTest {

    private final MaximumRepeating solution = new MaximumRepeating();

    @Test
    void examples() {
        assertEquals(2, solution.maxRepeating("ababc", "ab"));
        assertEquals(1, solution.maxRepeating("ababc", "ba"));
        assertEquals(0, solution.maxRepeating("ababc", "ac"));
        assertEquals(5, solution.maxRepeating("aaabaaaabaaabaaaabaaaabaaaabaaaaba", "aaaba"));
        assertEquals(3, solution.maxRepeating("baaab", "a"));
    }
}
