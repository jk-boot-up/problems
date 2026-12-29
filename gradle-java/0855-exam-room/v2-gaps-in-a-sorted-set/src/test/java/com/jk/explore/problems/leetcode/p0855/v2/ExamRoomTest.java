package com.jk.explore.problems.leetcode.p0855.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class ExamRoomTest {

    @Test
    void examples() {
        ExamRoom r = new ExamRoom(10);
        assertEquals(0, r.seat());
        assertEquals(9, r.seat());
        assertEquals(4, r.seat());
        assertEquals(2, r.seat());
        r.leave(4);
        assertEquals(5, r.seat());
        ExamRoom q = new ExamRoom(4);
        assertEquals(0, q.seat());
        assertEquals(3, q.seat());
        assertEquals(1, q.seat());
        assertEquals(2, q.seat());
        q.leave(1);
        q.leave(3);
        assertEquals(1, q.seat());
    }
}
