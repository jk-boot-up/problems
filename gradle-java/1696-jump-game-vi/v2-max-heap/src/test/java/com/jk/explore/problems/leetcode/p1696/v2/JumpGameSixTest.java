package com.jk.explore.problems.leetcode.p1696.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class JumpGameSixTest {

    private final JumpGameSix solution = new JumpGameSix();

    @Test
    void examples() {
        assertEquals(7, solution.maxResult(new int[]{1, -1, -2, 4, -7, 3}, 2));
        assertEquals(17, solution.maxResult(new int[]{10, -5, -2, 4, 0, 3}, 3));
        assertEquals(0, solution.maxResult(new int[]{1, -5, -20, 4, -1, 3, -6, -3}, 2));
        assertEquals(-5, solution.maxResult(new int[]{-5}, 9));
    }
}
