package com.jk.explore.problems.leetcode.p0636.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.List;

import static org.junit.jupiter.api.Assertions.*;

class ExclusiveTimeTest {

    private final ExclusiveTime solution = new ExclusiveTime();

    @Test
    void examples() {
        assertArrayEquals(new int[]{3, 4}, solution.exclusiveTime(2, List.of("0:start:0", "1:start:2", "1:end:5", "0:end:6")));
        assertArrayEquals(new int[]{8}, solution.exclusiveTime(1, List.of("0:start:0", "0:start:2", "0:end:5", "0:start:6", "0:end:6", "0:end:7")));
        assertArrayEquals(new int[]{7, 1}, solution.exclusiveTime(2, List.of("0:start:0", "0:start:2", "0:end:5", "1:start:6", "1:end:6", "0:end:7")));
    }
}
