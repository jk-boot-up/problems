package com.jk.explore.problems.leetcode.p2028.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class MissingRollsTest {

    private final MissingRolls solution = new MissingRolls();

    private void check(int[] rolls, int mean, int n) {
        int[] found = solution.missingRolls(rolls, mean, n);
        assertEquals(n, found.length);
        int sum = 0;
        for (int r : rolls) sum += r;
        for (int r : found) {
            assertTrue(r >= 1 && r <= 6);
            sum += r;
        }
        assertEquals(mean * (n + rolls.length), sum);
    }

    @Test
    void examples() {
        assertArrayEquals(new int[]{6, 6}, solution.missingRolls(new int[]{3, 2, 4, 3}, 4, 2));
        check(new int[]{1, 5, 6}, 3, 4);
        assertArrayEquals(new int[]{}, solution.missingRolls(new int[]{1, 2, 3, 4}, 6, 4));
        assertArrayEquals(new int[]{}, solution.missingRolls(new int[]{6, 6, 6}, 3, 1));
    }
}
