package com.jk.explore.problems.leetcode.p1482.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class DaysForBouquetsTest {

    private final DaysForBouquets solution = new DaysForBouquets();

    @Test
    void examples() {
        assertEquals(3, solution.minDays(new int[]{1, 10, 3, 10, 2}, 3, 1));
        assertEquals(-1, solution.minDays(new int[]{1, 10, 3, 10, 2}, 3, 2));
        assertEquals(12, solution.minDays(new int[]{7, 7, 7, 7, 12, 7, 7}, 2, 3));
        assertEquals(1000000000, solution.minDays(new int[]{1000000000, 1000000000}, 1, 1));
    }
}
