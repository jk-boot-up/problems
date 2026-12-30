package com.jk.explore.problems.leetcode.p0870.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.Arrays;

import static org.junit.jupiter.api.Assertions.*;

class AdvantageShuffleTest {

    private final AdvantageShuffle solution = new AdvantageShuffle();

    private void check(int wins, int[] a, int[] b) {
        int[] r = solution.advantageCount(a.clone(), b.clone());
        int count = 0;
        for (int i = 0; i < b.length; i++) if (r[i] > b[i]) count++;
        assertEquals(wins, count);
        int[] x = a.clone(), y = r.clone();
        Arrays.sort(x);
        Arrays.sort(y);
        assertArrayEquals(x, y);
    }

    @Test
    void examples() {
        check(4, new int[]{2, 7, 11, 15}, new int[]{1, 10, 4, 11});
        check(3, new int[]{12, 24, 8, 32}, new int[]{13, 25, 32, 11});
        check(0, new int[]{1, 1}, new int[]{1, 1});
        check(2, new int[]{2, 0, 4, 1, 2}, new int[]{9, 3, 0, 9, 9});
    }
}
