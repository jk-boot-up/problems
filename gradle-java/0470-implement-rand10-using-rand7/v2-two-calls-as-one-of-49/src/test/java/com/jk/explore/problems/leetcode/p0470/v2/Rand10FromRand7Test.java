package com.jk.explore.problems.leetcode.p0470.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class Rand10FromRand7Test {

    private final Rand10FromRand7 solution = new Rand10FromRand7();

    @Test
    void examples() {
        int[] count = new int[11];
        for (int i = 0; i < 100_000; i++) count[solution.rand10()]++;
        assertEquals(0, count[0]);
        for (int v = 1; v <= 10; v++) assertTrue(Math.abs(count[v] - 10_000) < 800, v + " occurred " + count[v] + " times");
    }
}
