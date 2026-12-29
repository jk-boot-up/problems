package com.jk.explore.problems.leetcode.p2365.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class TaskSchedulerInOrderTest {

    private final TaskSchedulerInOrder solution = new TaskSchedulerInOrder();

    @Test
    void examples() {
        assertEquals(9L, solution.taskSchedulerII(new int[]{1, 2, 1, 2, 3, 1}, 3));
        assertEquals(6L, solution.taskSchedulerII(new int[]{5, 8, 8, 5}, 2));
        assertEquals(3L, solution.taskSchedulerII(new int[]{1, 2, 3}, 1));
        assertEquals(7L, solution.taskSchedulerII(new int[]{4, 4, 4}, 2));
    }
}
