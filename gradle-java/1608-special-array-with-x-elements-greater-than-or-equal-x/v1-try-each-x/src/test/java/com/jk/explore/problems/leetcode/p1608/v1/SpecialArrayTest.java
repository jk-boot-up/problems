package com.jk.explore.problems.leetcode.p1608.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class SpecialArrayTest {

    private final SpecialArray solution = new SpecialArray();

    @Test
    void examples() {
        assertEquals(2, solution.specialArray(new int[]{3, 5}));
        assertEquals(-1, solution.specialArray(new int[]{0, 0}));
        assertEquals(3, solution.specialArray(new int[]{0, 4, 3, 0, 4}));
        assertEquals(-1, solution.specialArray(new int[]{3, 6, 7, 7, 0}));
    }
}
