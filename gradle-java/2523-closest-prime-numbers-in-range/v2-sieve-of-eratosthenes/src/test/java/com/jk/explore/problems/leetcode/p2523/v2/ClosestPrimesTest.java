package com.jk.explore.problems.leetcode.p2523.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class ClosestPrimesTest {

    private final ClosestPrimes solution = new ClosestPrimes();

    @Test
    void examples() {
        assertArrayEquals(new int[]{11, 13}, solution.closestPrimes(10, 19));
        assertArrayEquals(new int[]{-1, -1}, solution.closestPrimes(4, 6));
        assertArrayEquals(new int[]{2, 3}, solution.closestPrimes(1, 1000000));
        assertArrayEquals(new int[]{29, 31}, solution.closestPrimes(19, 31));
        assertArrayEquals(new int[]{-1, -1}, solution.closestPrimes(1, 1));
    }
}
