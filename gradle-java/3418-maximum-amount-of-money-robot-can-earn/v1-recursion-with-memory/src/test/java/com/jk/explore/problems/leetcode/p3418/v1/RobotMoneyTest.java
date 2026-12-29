package com.jk.explore.problems.leetcode.p3418.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class RobotMoneyTest {

    private final RobotMoney solution = new RobotMoney();

    @Test
    void examples() {
        assertEquals(8, solution.maximumAmount(new int[][]{{0, 1, -1}, {1, -2, 3}, {2, -3, 4}}));
        assertEquals(40, solution.maximumAmount(new int[][]{{10, 10, 10}, {10, 10, 10}}));
        assertEquals(0, solution.maximumAmount(new int[][]{{-5}}));
        assertEquals(-3, solution.maximumAmount(new int[][]{{-5, -3, -4}}));
    }
}
