package com.jk.explore.problems.leetcode.p0868.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class BinaryGapTest {

    private final BinaryGap solution = new BinaryGap();

    @Test
    void examples() {
        assertEquals(2, solution.binaryGap(22));
        assertEquals(0, solution.binaryGap(8));
        assertEquals(2, solution.binaryGap(5));
        assertEquals(1, solution.binaryGap(6));
    }
}
