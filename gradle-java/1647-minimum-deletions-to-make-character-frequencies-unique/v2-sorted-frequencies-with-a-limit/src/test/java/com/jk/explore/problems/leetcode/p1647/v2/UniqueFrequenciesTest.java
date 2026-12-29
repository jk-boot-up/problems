package com.jk.explore.problems.leetcode.p1647.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class UniqueFrequenciesTest {

    private final UniqueFrequencies solution = new UniqueFrequencies();

    @Test
    void examples() {
        assertEquals(0, solution.minDeletions("aab"));
        assertEquals(2, solution.minDeletions("aaabbbcc"));
        assertEquals(2, solution.minDeletions("ceabaacb"));
        assertEquals(3, solution.minDeletions("abcd"));
    }
}
