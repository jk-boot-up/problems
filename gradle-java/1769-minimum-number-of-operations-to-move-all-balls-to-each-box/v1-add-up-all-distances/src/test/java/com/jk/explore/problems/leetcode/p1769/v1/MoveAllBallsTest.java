package com.jk.explore.problems.leetcode.p1769.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class MoveAllBallsTest {

    private final MoveAllBalls solution = new MoveAllBalls();

    @Test
    void examples() {
        assertArrayEquals(new int[]{1, 1, 3}, solution.minOperations("110"));
        assertArrayEquals(new int[]{11, 8, 5, 4, 3, 4}, solution.minOperations("001011"));
        assertArrayEquals(new int[]{0}, solution.minOperations("1"));
    }
}
