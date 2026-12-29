package com.jk.explore.problems.leetcode.p0974.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class SubarraysDivisibleByKTest {

    private final SubarraysDivisibleByK solution = new SubarraysDivisibleByK();

    @Test
    void examples() {
        assertEquals(7, solution.subarraysDivByK(new int[]{4, 5, 0, -2, -3, 1}, 5));
        assertEquals(0, solution.subarraysDivByK(new int[]{5}, 9));
        assertEquals(2, solution.subarraysDivByK(new int[]{-1, 2, 9}, 2));
        assertEquals(6, solution.subarraysDivByK(new int[]{0, 0, 0}, 3));
    }
}
