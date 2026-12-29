package com.jk.explore.problems.leetcode.p1801.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class OrdersInBacklogTest {

    private final OrdersInBacklog solution = new OrdersInBacklog();

    @Test
    void examples() {
        assertEquals(6, solution.getNumberOfBacklogOrders(new int[][]{{10, 5, 0}, {15, 2, 1}, {25, 1, 1}, {30, 4, 0}}));
        assertEquals(999999984, solution.getNumberOfBacklogOrders(new int[][]{{7, 1000000000, 1}, {15, 3, 0}, {5, 999999995, 0}, {5, 1, 1}}));
        assertEquals(0, solution.getNumberOfBacklogOrders(new int[][]{{5, 3, 0}, {5, 3, 1}}));
    }
}
