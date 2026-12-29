package com.jk.explore.problems.leetcode.p3069.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class DistributeElementsTest {

    private final DistributeElements solution = new DistributeElements();

    @Test
    void examples() {
        assertArrayEquals(new int[]{2, 3, 1}, solution.resultArray(new int[]{2, 1, 3}));
        assertArrayEquals(new int[]{5, 3, 4, 8}, solution.resultArray(new int[]{5, 4, 3, 8}));
        assertArrayEquals(new int[]{1, 2, 3, 4}, solution.resultArray(new int[]{1, 2, 3, 4}));
    }
}
