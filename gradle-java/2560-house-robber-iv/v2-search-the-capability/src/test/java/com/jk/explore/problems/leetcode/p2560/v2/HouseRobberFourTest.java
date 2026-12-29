package com.jk.explore.problems.leetcode.p2560.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class HouseRobberFourTest {

    private final HouseRobberFour solution = new HouseRobberFour();

    @Test
    void examples() {
        assertEquals(5, solution.minCapability(new int[]{2, 3, 5, 9}, 2));
        assertEquals(2, solution.minCapability(new int[]{2, 7, 9, 3, 1}, 2));
        assertEquals(9, solution.minCapability(new int[]{9, 9, 9}, 1));
        assertEquals(4, solution.minCapability(new int[]{4, 1, 3, 1, 2}, 3));
    }
}
