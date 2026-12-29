package com.jk.explore.problems.leetcode.p3432.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class EvenPartitionsTest {

    private final EvenPartitions solution = new EvenPartitions();

    @Test
    void examples() {
        assertEquals(4, solution.countPartitions(new int[]{10, 10, 3, 7, 6}));
        assertEquals(0, solution.countPartitions(new int[]{1, 2, 2}));
        assertEquals(3, solution.countPartitions(new int[]{2, 4, 6, 8}));
    }
}
