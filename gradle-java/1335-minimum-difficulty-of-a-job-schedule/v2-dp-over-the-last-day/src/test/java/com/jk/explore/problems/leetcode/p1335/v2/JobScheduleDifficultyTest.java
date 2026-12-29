package com.jk.explore.problems.leetcode.p1335.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class JobScheduleDifficultyTest {

    private final JobScheduleDifficulty solution = new JobScheduleDifficulty();

    @Test
    void examples() {
        assertEquals(7, solution.minDifficulty(new int[]{6, 5, 4, 3, 2, 1}, 2));
        assertEquals(-1, solution.minDifficulty(new int[]{9, 9, 9}, 4));
        assertEquals(3, solution.minDifficulty(new int[]{1, 1, 1}, 3));
        assertEquals(843, solution.minDifficulty(new int[]{11, 111, 22, 222, 33, 333, 44, 444}, 6));
        assertEquals(15, solution.minDifficulty(new int[]{7, 1, 7, 1, 7, 1}, 3));
        assertEquals(5, solution.minDifficulty(new int[]{5}, 1));
    }
}
