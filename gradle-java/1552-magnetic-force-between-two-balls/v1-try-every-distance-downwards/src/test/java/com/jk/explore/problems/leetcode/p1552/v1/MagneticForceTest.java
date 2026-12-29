package com.jk.explore.problems.leetcode.p1552.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class MagneticForceTest {

    private final MagneticForce solution = new MagneticForce();

    @Test
    void examples() {
        assertEquals(3, solution.maxDistance(new int[]{1, 2, 3, 4, 7}, 3));
        assertEquals(999999999, solution.maxDistance(new int[]{5, 4, 3, 2, 1, 1000000000}, 2));
        assertEquals(1, solution.maxDistance(new int[]{1, 2, 3}, 3));
        assertEquals(5, solution.maxDistance(new int[]{79, 74, 57, 22}, 4));
    }
}
