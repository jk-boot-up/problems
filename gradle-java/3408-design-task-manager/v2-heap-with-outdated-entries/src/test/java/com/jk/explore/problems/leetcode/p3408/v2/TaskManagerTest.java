package com.jk.explore.problems.leetcode.p3408.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.List;

import static org.junit.jupiter.api.Assertions.*;

class TaskManagerTest {

    @Test
    void examples() {
        TaskManager m = new TaskManager(List.of(List.of(1, 101, 10), List.of(2, 102, 20), List.of(3, 103, 15)));
        m.add(4, 104, 5);
        m.edit(102, 8);
        assertEquals(3, m.execTop());
        m.rmv(101);
        m.add(5, 105, 15);
        assertEquals(5, m.execTop());
        m.edit(104, 8);
        assertEquals(4, m.execTop());
        assertEquals(2, m.execTop());
        assertEquals(-1, m.execTop());
    }
}
