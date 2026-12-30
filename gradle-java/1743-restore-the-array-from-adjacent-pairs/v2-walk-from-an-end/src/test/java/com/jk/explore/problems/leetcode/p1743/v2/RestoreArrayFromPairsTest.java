package com.jk.explore.problems.leetcode.p1743.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.ArrayList;
import java.util.Collections;
import java.util.List;
import java.util.Random;

import static org.junit.jupiter.api.Assertions.*;

class RestoreArrayFromPairsTest {

    private final RestoreArrayFromPairs solution = new RestoreArrayFromPairs();

    private void check(int... expected) {
        List<int[]> pairs = new ArrayList<>();
        for (int i = 1; i < expected.length; i++) pairs.add(i % 2 == 0 ? new int[]{expected[i], expected[i - 1]} : new int[]{expected[i - 1], expected[i]});
        Collections.shuffle(pairs, new Random(7));
        int[] got = solution.restoreArray(pairs.toArray(new int[0][]));
        if (got[0] != expected[0]) for (int i = 0, j = got.length - 1; i < j; i++, j--) {
            int t = got[i];
            got[i] = got[j];
            got[j] = t;
        }
        assertArrayEquals(expected, got);
    }

    @Test
    void examples() {
        check(1, 2, 3, 4);
        check(-2, 4, 1, -3);
        check(100000, -100000);
        check(5, 9, -1, 0, 7, 3, 12);
    }
}
