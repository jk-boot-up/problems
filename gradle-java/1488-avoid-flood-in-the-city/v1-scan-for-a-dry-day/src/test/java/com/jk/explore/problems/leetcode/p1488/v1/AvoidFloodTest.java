package com.jk.explore.problems.leetcode.p1488.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.HashSet;
import java.util.Set;

import static org.junit.jupiter.api.Assertions.*;

class AvoidFloodTest {

    private final AvoidFlood solution = new AvoidFlood();

    private void valid(int... rains) {
        int[] out = solution.avoidFlood(rains);
        assertEquals(rains.length, out.length);
        Set<Integer> full = new HashSet<>();
        for (int i = 0; i < rains.length; i++) {
            if (rains[i] > 0) {
                assertEquals(-1, out[i]);
                assertTrue(full.add(rains[i]));
            } else {
                assertTrue(out[i] > 0);
                full.remove(out[i]);
            }
        }
    }

    @Test
    void examples() {
        valid(1, 2, 3, 4);
        valid(1, 2, 0, 0, 2, 1);
        valid(69, 0, 0, 0, 69);
        valid(1, 0, 2, 0, 2, 1);
        assertArrayEquals(new int[]{}, solution.avoidFlood(new int[]{1, 2, 0, 1, 2}));
        assertArrayEquals(new int[]{}, solution.avoidFlood(new int[]{0, 1, 1}));
    }
}
