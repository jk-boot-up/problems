package com.jk.explore.problems.leetcode.p0707.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class MyLinkedListTest {

    @Test
    void examples() {
        MyLinkedList l = new MyLinkedList();
        l.addAtHead(1);
        l.addAtTail(3);
        l.addAtIndex(1, 2);
        assertEquals(2, l.get(1));
        l.deleteAtIndex(1);
        assertEquals(3, l.get(1));
        assertEquals(-1, l.get(2));
        l.addAtIndex(5, 9);
        assertEquals(-1, l.get(5));
        l.addAtIndex(2, 7);
        assertEquals(7, l.get(2));
        l.deleteAtIndex(0);
        assertEquals(3, l.get(0));
        l.deleteAtIndex(3);
        assertEquals(7, l.get(1));
    }
}
