package com.jk.explore.problems.leetcode.p0630.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class CourseScheduleTest {

    private final CourseSchedule solution = new CourseSchedule();

    @Test
    void examples() {
        assertEquals(3, solution.scheduleCourse(new int[][]{{100, 200}, {200, 1300}, {1000, 1250}, {2000, 3200}}));
        assertEquals(1, solution.scheduleCourse(new int[][]{{1, 2}}));
        assertEquals(0, solution.scheduleCourse(new int[][]{{3, 2}, {4, 3}}));
        assertEquals(4, solution.scheduleCourse(new int[][]{{5, 5}, {4, 6}, {2, 6}, {1, 8}, {3, 10}}));
    }
}
