package com.jk.explore.problems.leetcode.p1652.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class DefuseTheBombTest {

    private final DefuseTheBomb solution = new DefuseTheBomb();

    @Test
    void examples() {
        assertArrayEquals(new int[]{12, 10, 16, 13}, solution.decrypt(new int[]{5, 7, 1, 4}, 3));
        assertArrayEquals(new int[]{0, 0, 0, 0}, solution.decrypt(new int[]{1, 2, 3, 4}, 0));
        assertArrayEquals(new int[]{12, 5, 6, 13}, solution.decrypt(new int[]{2, 4, 9, 3}, -2));
        assertArrayEquals(new int[]{0}, solution.decrypt(new int[]{7}, 0));
    }
}
