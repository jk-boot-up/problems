package com.jk.explore.problems.leetcode.p0430.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.ArrayList;
import java.util.List;

import static org.junit.jupiter.api.Assertions.*;

class FlattenMultilevelListTest {

    private final FlattenMultilevelList solution = new FlattenMultilevelList();

    private FlattenMultilevelList.Node list(int... values) {
        FlattenMultilevelList.Node head = null, last = null;
        for (int v : values) {
            FlattenMultilevelList.Node n = new FlattenMultilevelList.Node(v);
            n.prev = last;
            if (last == null) head = n;
            else last.next = n;
            last = n;
        }
        return head;
    }

    private List<Integer> read(FlattenMultilevelList.Node n) {
        List<Integer> out = new ArrayList<>();
        for (; n != null; n = n.next) {
            assertNull(n.child);
            if (n.next != null) assertSame(n, n.next.prev);
            out.add(n.val);
        }
        return out;
    }

    @Test
    void examples() {
        FlattenMultilevelList.Node a = list(1, 2, 3, 4, 5, 6), b = list(7, 8, 9, 10), c = list(11, 12);
        a.next.next.child = b;
        b.next.child = c;
        assertEquals(List.of(1, 2, 3, 7, 8, 11, 12, 9, 10, 4, 5, 6), read(solution.flatten(a)));
        FlattenMultilevelList.Node d = list(1, 2);
        d.child = list(3);
        assertEquals(List.of(1, 3, 2), read(solution.flatten(d)));
        assertNull(solution.flatten(null));
    }
}
