package com.jk.explore.problems.leetcode.p0729.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class MyCalendarTest {

    @Test
    void examples() {
        MyCalendar c = new MyCalendar();
        assertTrue(c.book(10, 20));
        assertFalse(c.book(15, 25));
        assertTrue(c.book(20, 30));
        assertFalse(c.book(5, 40));
        assertFalse(c.book(22, 25));
        assertTrue(c.book(5, 10));
    }
}
