package com.jk.explore.problems.leetcode.p1146.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class SnapshotArrayTest {

    @Test
    void examples() {
        SnapshotArray a = new SnapshotArray(3);
        a.set(0, 5);
        assertEquals(0, a.snap());
        a.set(0, 6);
        assertEquals(5, a.get(0, 0));
        assertEquals(1, a.snap());
        assertEquals(2, a.snap());
        a.set(0, 9);
        assertEquals(6, a.get(0, 2));
        assertEquals(0, a.get(1, 2));
        assertEquals(3, a.snap());
        assertEquals(9, a.get(0, 3));
    }
}
