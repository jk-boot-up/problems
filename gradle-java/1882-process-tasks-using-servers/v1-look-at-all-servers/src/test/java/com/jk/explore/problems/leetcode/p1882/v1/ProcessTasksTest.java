package com.jk.explore.problems.leetcode.p1882.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class ProcessTasksTest {

    private final ProcessTasks solution = new ProcessTasks();

    @Test
    void examples() {
        assertArrayEquals(new int[]{2, 2, 0, 2, 1, 2}, solution.assignTasks(new int[]{3, 3, 2}, new int[]{1, 2, 3, 2, 1, 2}));
        assertArrayEquals(new int[]{1, 4, 1, 4, 1, 3, 2}, solution.assignTasks(new int[]{5, 1, 4, 3, 2}, new int[]{2, 1, 2, 4, 5, 2, 1}));
        assertArrayEquals(new int[]{0, 0, 0}, solution.assignTasks(new int[]{7}, new int[]{5, 5, 5}));
    }
}
