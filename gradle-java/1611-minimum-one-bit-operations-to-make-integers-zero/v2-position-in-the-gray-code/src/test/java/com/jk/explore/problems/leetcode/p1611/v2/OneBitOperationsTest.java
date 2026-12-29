package com.jk.explore.problems.leetcode.p1611.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class OneBitOperationsTest {

    private final OneBitOperations solution = new OneBitOperations();

    @Test
    void examples() {
        assertEquals(2, solution.minimumOneBitOperations(3));
        assertEquals(4, solution.minimumOneBitOperations(6));
        assertEquals(0, solution.minimumOneBitOperations(0));
        assertEquals(14, solution.minimumOneBitOperations(9));
        assertEquals(1023, solution.minimumOneBitOperations(512));
    }
}
