package com.jk.explore.problems.leetcode.p1534.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class GoodTripletsTest {

    private final GoodTriplets solution = new GoodTriplets();

    @Test
    void examples() {
        assertEquals(4, solution.countGoodTriplets(new int[]{3, 0, 1, 1, 9, 7}, 7, 2, 3));
        assertEquals(0, solution.countGoodTriplets(new int[]{1, 1, 2, 2, 3}, 0, 0, 1));
        assertEquals(4, solution.countGoodTriplets(new int[]{5, 5, 5, 5}, 0, 0, 0));
    }
}
