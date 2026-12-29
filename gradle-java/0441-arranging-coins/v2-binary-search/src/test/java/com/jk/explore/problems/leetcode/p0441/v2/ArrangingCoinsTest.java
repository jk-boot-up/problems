package com.jk.explore.problems.leetcode.p0441.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class ArrangingCoinsTest {

    private final ArrangingCoins solution = new ArrangingCoins();

    @Test
    void examples() {
        assertEquals(2, solution.arrangeCoins(5));
        assertEquals(3, solution.arrangeCoins(8));
        assertEquals(1, solution.arrangeCoins(1));
        assertEquals(65535, solution.arrangeCoins(2147483647));
        assertEquals(4, solution.arrangeCoins(10));
    }
}
