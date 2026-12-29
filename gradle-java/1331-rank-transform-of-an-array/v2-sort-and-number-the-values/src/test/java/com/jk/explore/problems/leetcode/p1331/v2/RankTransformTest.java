package com.jk.explore.problems.leetcode.p1331.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class RankTransformTest {

    private final RankTransform solution = new RankTransform();

    @Test
    void examples() {
        assertArrayEquals(new int[]{4, 1, 2, 3}, solution.arrayRankTransform(new int[]{40, 10, 20, 30}));
        assertArrayEquals(new int[]{1, 1, 1}, solution.arrayRankTransform(new int[]{100, 100, 100}));
        assertArrayEquals(new int[]{5, 3, 4, 2, 8, 6, 7, 1, 3}, solution.arrayRankTransform(new int[]{37, 12, 28, 9, 100, 56, 80, 5, 12}));
        assertArrayEquals(new int[]{}, solution.arrayRankTransform(new int[]{}));
    }
}
