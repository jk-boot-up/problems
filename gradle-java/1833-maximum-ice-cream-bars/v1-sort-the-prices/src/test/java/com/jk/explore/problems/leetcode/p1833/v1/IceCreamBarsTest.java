package com.jk.explore.problems.leetcode.p1833.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class IceCreamBarsTest {

    private final IceCreamBars solution = new IceCreamBars();

    @Test
    void examples() {
        assertEquals(4, solution.maxIceCream(new int[]{1, 3, 2, 4, 1}, 7));
        assertEquals(0, solution.maxIceCream(new int[]{10, 6, 8, 7, 7, 8}, 5));
        assertEquals(6, solution.maxIceCream(new int[]{1, 6, 3, 1, 2, 5}, 20));
    }
}
