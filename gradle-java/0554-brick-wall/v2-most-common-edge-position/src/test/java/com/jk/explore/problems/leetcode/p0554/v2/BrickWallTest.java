package com.jk.explore.problems.leetcode.p0554.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.List;

import static org.junit.jupiter.api.Assertions.*;

class BrickWallTest {

    private final BrickWall solution = new BrickWall();

    @Test
    void examples() {
        assertEquals(2, solution.leastBricks(List.of(List.of(1, 2, 2, 1), List.of(3, 1, 2), List.of(1, 3, 2), List.of(2, 4), List.of(3, 1, 2), List.of(1, 3, 1, 1))));
        assertEquals(3, solution.leastBricks(List.of(List.of(1), List.of(1), List.of(1))));
        assertEquals(0, solution.leastBricks(List.of(List.of(1, 1), List.of(1, 1))));
    }
}
