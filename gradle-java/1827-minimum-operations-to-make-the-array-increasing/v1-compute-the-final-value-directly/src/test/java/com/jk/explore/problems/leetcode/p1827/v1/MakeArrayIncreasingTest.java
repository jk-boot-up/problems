package com.jk.explore.problems.leetcode.p1827.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class MakeArrayIncreasingTest {

    private final MakeArrayIncreasing solution = new MakeArrayIncreasing();

    @Test
    void examples() {
        assertEquals(3, solution.minOperations(new int[]{1, 1, 1}));
        assertEquals(14, solution.minOperations(new int[]{1, 5, 2, 4, 1}));
        assertEquals(0, solution.minOperations(new int[]{8}));
    }
}
