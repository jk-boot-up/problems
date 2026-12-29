package com.jk.explore.problems.leetcode.p0611.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class ValidTriangleNumberTest {

    private final ValidTriangleNumber solution = new ValidTriangleNumber();

    @Test
    void examples() {
        assertEquals(3, solution.triangleNumber(new int[]{2, 2, 3, 4}));
        assertEquals(4, solution.triangleNumber(new int[]{4, 2, 3, 4}));
        assertEquals(0, solution.triangleNumber(new int[]{0, 0, 0}));
        assertEquals(0, solution.triangleNumber(new int[]{1, 2, 3}));
    }
}
