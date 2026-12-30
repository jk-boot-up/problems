package com.jk.explore.problems.leetcode.p0401.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.HashSet;
import java.util.List;
import java.util.Set;

import static org.junit.jupiter.api.Assertions.*;

class BinaryWatchTest {

    private final BinaryWatch solution = new BinaryWatch();

    @Test
    void examples() {
        assertEquals(Set.of("0:01", "0:02", "0:04", "0:08", "0:16", "0:32", "1:00", "2:00", "4:00", "8:00"), new HashSet<>(solution.readBinaryWatch(1)));
        assertEquals(List.of(), solution.readBinaryWatch(9));
        assertEquals(List.of("0:00"), solution.readBinaryWatch(0));
        assertEquals(44, solution.readBinaryWatch(2).size());
    }
}
