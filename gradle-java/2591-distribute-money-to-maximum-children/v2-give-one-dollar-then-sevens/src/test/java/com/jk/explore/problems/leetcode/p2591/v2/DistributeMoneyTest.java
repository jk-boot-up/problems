package com.jk.explore.problems.leetcode.p2591.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class DistributeMoneyTest {

    private final DistributeMoney solution = new DistributeMoney();

    @Test
    void examples() {
        assertEquals(1, solution.distMoney(20, 3));
        assertEquals(2, solution.distMoney(16, 2));
        assertEquals(-1, solution.distMoney(2, 3));
        assertEquals(1, solution.distMoney(17, 2));
        assertEquals(0, solution.distMoney(12, 2));
        assertEquals(0, solution.distMoney(3, 3));
    }
}
