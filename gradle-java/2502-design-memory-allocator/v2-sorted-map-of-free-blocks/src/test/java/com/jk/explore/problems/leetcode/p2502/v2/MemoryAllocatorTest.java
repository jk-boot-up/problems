package com.jk.explore.problems.leetcode.p2502.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class MemoryAllocatorTest {

    @Test
    void examples() {
        MemoryAllocator m = new MemoryAllocator(10);
        assertEquals(0, m.allocate(1, 1));
        assertEquals(1, m.allocate(1, 2));
        assertEquals(2, m.allocate(1, 3));
        assertEquals(1, m.freeMemory(2));
        assertEquals(3, m.allocate(3, 4));
        assertEquals(1, m.allocate(1, 1));
        assertEquals(6, m.allocate(1, 1));
        assertEquals(3, m.freeMemory(1));
        assertEquals(-1, m.allocate(10, 2));
        assertEquals(0, m.freeMemory(7));
        assertEquals(1, m.freeMemory(3));
        assertEquals(3, m.freeMemory(4));
        assertEquals(0, m.allocate(10, 9));
    }
}
