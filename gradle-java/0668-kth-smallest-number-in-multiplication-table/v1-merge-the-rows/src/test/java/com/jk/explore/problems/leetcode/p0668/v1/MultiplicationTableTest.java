package com.jk.explore.problems.leetcode.p0668.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class MultiplicationTableTest {

    private final MultiplicationTable solution = new MultiplicationTable();

    @Test
    void examples() {
        assertEquals(3, solution.findKthNumber(3, 3, 5));
        assertEquals(6, solution.findKthNumber(2, 3, 6));
        assertEquals(1, solution.findKthNumber(1, 1, 1));
        assertEquals(126, solution.findKthNumber(42, 34, 401));
    }
}
