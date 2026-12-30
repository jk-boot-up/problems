package com.jk.explore.problems.leetcode.p0528.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.Random;

import static org.junit.jupiter.api.Assertions.*;

class RandomPickWithWeightTest {

    @Test
    void examples() {
        assertEquals(0, new RandomPickWithWeight(new int[]{1}).pickIndex());
        RandomPickWithWeight p = new RandomPickWithWeight(new int[]{1, 3, 6}, new Random(7));
        int[] seen = new int[3];
        for (int i = 0; i < 100_000; i++) seen[p.pickIndex()]++;
        assertEquals(10_000, seen[0], 700);
        assertEquals(30_000, seen[1], 1000);
        assertEquals(60_000, seen[2], 1000);
    }
}
