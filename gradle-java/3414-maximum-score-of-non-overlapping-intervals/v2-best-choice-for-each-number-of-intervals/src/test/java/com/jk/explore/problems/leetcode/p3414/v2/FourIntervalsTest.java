package com.jk.explore.problems.leetcode.p3414.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.ArrayList;
import java.util.List;

import static org.junit.jupiter.api.Assertions.*;

class FourIntervalsTest {

    private final FourIntervals solution = new FourIntervals();

    private int[] choose(int[][] intervals) {
        List<List<Integer>> in = new ArrayList<>();
        for (int[] x : intervals) in.add(List.of(x[0], x[1], x[2]));
        return solution.maximumWeight(in);
    }

    @Test
    void examples() {
        assertArrayEquals(new int[]{2, 3}, choose(new int[][]{{1, 3, 2}, {4, 5, 2}, {1, 5, 5}, {6, 9, 3}, {6, 7, 1}, {8, 9, 1}}));
        assertArrayEquals(new int[]{1, 3, 5, 6}, choose(new int[][]{{5, 8, 1}, {6, 7, 7}, {4, 7, 3}, {9, 10, 6}, {7, 8, 2}, {11, 14, 3}, {3, 5, 5}}));
        assertArrayEquals(new int[]{0}, choose(new int[][]{{1, 5, 4}, {5, 9, 4}}));
    }
}
