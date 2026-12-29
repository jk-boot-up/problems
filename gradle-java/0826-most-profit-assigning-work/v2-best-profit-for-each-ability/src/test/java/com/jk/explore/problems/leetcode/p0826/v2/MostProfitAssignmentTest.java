package com.jk.explore.problems.leetcode.p0826.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class MostProfitAssignmentTest {

    private final MostProfitAssignment solution = new MostProfitAssignment();

    @Test
    void examples() {
        assertEquals(100, solution.maxProfitAssignment(new int[]{2, 4, 6, 8, 10}, new int[]{10, 20, 30, 40, 50}, new int[]{4, 5, 6, 7}));
        assertEquals(0, solution.maxProfitAssignment(new int[]{85, 47, 57}, new int[]{24, 66, 99}, new int[]{40, 25, 25}));
        assertEquals(120, solution.maxProfitAssignment(new int[]{5, 3, 5}, new int[]{10, 60, 20}, new int[]{9, 4, 2}));
    }
}
