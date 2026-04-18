"""Array module

When completing an operation with an Array:
1. Array + Any: each element completes an operation with the second arg
2. Array + Array: operations are completed with pairs of elements of both Arrays

(this module was written long ago for fun and has a lot of completely unnecessary logic)"""
import math
from typing import Any, Callable, Iterable, Sequence


class Array:
    """Array module
    Allows for processing a lot of data
    
    basically homebrewn numpy"""
    def __init__(self, l: Iterable | None = None):
        self.__elems: list = list(l) if l is not None else []
    def append(self,e):
        self.__elems.append(e)
    def extend(self,arr2):
        self.__elems.extend(arr2)

    def __complete_operation(self, other, func: Callable) -> "Array":
        """If the second argument to an operation is an Array, 
        perform the operation on pairs of elements of start Arrays.

        If it is NOT an Array, perform the operation on each element 
        of the Array with the other as second argument.
        """
        if isinstance(other, Array):
            return Array(
                map(lambda t: func(t[0], t[1]), zip(self.__elems, other.__elems))
            )
        return Array(map(lambda a: func(a, other), self.__elems))

    def __complete_operation_inplace(self, other, func: Callable) -> "Array":
        if isinstance(other, Array):
            self.__elems = list(
                map(lambda t: func(t[0], t[1]), zip(self.__elems, other.__elems))
            )
            return self
        self.__elems = list(map(lambda a: func(a, other), self.__elems))
        return self

    def __add__(self, other) -> "Array":
        return self.__complete_operation(other, lambda a, b: a + b)

    def __sub__(self, other) -> "Array":
        return self.__complete_operation(other, lambda a, b: a - b)

    def __truediv__(self, other) -> "Array":
        return self.__complete_operation(other, lambda a, b: a / b)

    def __floordiv__(self, other) -> "Array":
        return self.__complete_operation(other, lambda a, b: a // b)

    def __mul__(self, other) -> "Array":
        return self.__complete_operation(other, lambda a, b: a * b)

    def __eq__(self, other) -> "Array":
        return self.__complete_operation(other, lambda a, b: a == b)

    def __ne__(self, other) -> "Array":
        return self.__complete_operation(other, lambda a, b: a != b)

    def __lt__(self, other) -> "Array":
        return self.__complete_operation(other, lambda a, b: a < b)

    def __gt__(self, other) -> "Array":
        return self.__complete_operation(other, lambda a, b: a > b)

    def __ge__(self, other) -> "Array":
        return self.__complete_operation(other, lambda a, b: a >= b)

    def __le__(self, other) -> "Array":
        return self.__complete_operation(other, lambda a, b: a <= b)

    def __mod__(self, other) -> "Array":
        return self.__complete_operation(other, lambda a, b: a % b)

    def __and__(self, other) -> "Array":
        return self.__complete_operation(other, lambda a, b: a & b)

    def __or__(self, other) -> "Array":
        return self.__complete_operation(other, lambda a, b: a | b)

    def __xor__(self, other) -> "Array":
        return self.__complete_operation(other, lambda a, b: a ^ b)

    def __rshift__(self, other) -> "Array":
        return self.__complete_operation(other, lambda a, b: a >> b)

    def __lshift__(self, other) -> "Array":
        return self.__complete_operation(other, lambda a, b: a << b)

    def __pow__(self, other) -> "Array":
        return self.__complete_operation(other, lambda a, b: a**b)

    def __matmul__(self, other: Any) -> "Array":
        return self.__complete_operation(other, lambda a, b: a @ b)

    def __radd__(self, other: Any) -> "Array":
        return self.__complete_operation(other, lambda a, b: b + a)

    def __rsub__(self, other: Any) -> "Array":
        return self.__complete_operation(other, lambda a, b: b - a)

    def __rtruediv__(self, other: Any) -> "Array":
        return self.__complete_operation(other, lambda a, b: b / a)

    def __rfloordiv__(self, other: Any) -> "Array":
        return self.__complete_operation(other, lambda a, b: b // a)

    def __rmul__(self, other: Any) -> "Array":
        return self.__complete_operation(other, lambda a, b: b * a)

    def __rmod__(self, other: Any) -> "Array":
        return self.__complete_operation(other, lambda a, b: b % a)

    def __rand__(self, other: Any) -> "Array":
        return self.__complete_operation(other, lambda a, b: b & a)

    def __ror__(self, other: Any) -> "Array":
        return self.__complete_operation(other, lambda a, b: b | a)

    def __rxor__(self, other: Any) -> "Array":
        return self.__complete_operation(other, lambda a, b: b ^ a)

    def __rrshift__(self, other: Any) -> "Array":
        return self.__complete_operation(other, lambda a, b: b >> a)

    def __rlshift__(self, other: Any) -> "Array":
        return self.__complete_operation(other, lambda a, b: b << a)

    def __rpow__(self, other: Any) -> "Array":
        return self.__complete_operation(other, lambda a, b: b**a)

    def __rmatmul__(self, other: Any) -> "Array":
        return self.__complete_operation(other, lambda a, b: b @ a)

    def __call__(self, *args, **kwargs) -> "Array":
        return Array([i(*args, **kwargs) for i in self.__elems])

    def __getitem__(self, index: int | Iterable[int]) -> "Array":
        if isinstance(index, Iterable):
            return [self.__elems[i] for i in index]
        return self.__elems[index]

    def equal(self, other: "Array") -> bool:
        """Given a second array, check if all elements match,
        or given a single object, check if all elements are equal to the arg.

        Args:
            other ("Array" | T): _description_

        Returns:
            bool: _description_
        """
        if isinstance(other, Array):
            if len(self.__elems!=other.__elems):
                return False
            for a, b in zip(self.__elems, other.__elems):
                if a != b:
                    return False
            return True
        for i in self.__elems:
            if i != other:
                return False
        return True

    def __repr__(self):
        return f"[{", ".join(map(repr,self.__elems))}]"

    def __str__(self):
        return f"[{", ".join(map(repr,self.__elems))}]"

    def __iter__(self):
        return iter(self.__elems)

    def __contains__(self, other) -> bool:
        return other in self.__elems

    def __reversed__(self) -> "Array":
        return self.__class__(reversed(self.__elems))

    def __setitem__(self, a: int, b) -> None:
        self.__elems[a] = b

    def __len__(self) -> int:
        return len(self.__elems)

    def apply_function_inplace(self, func: Callable) -> "Array":
        """Apply a single argument function to all elements in place."""
        self.__elems = list(map(func, self.__elems))
        return self

    def apply_function(self, func: Callable) -> "Array":
        """Apply a single argument function to all elements and write result to a new Array."""
        a = Array(self)
        return a.apply_function_inplace(func)

    def __neg__(self):
        self.__elems = list(map(lambda x: -x, self.__elems))

    def __pos__(self):
        self.__elems = list(map(lambda x: +x, self.__elems))

    def __invert__(self):
        self.__elems = list(map(lambda x: ~x, self.__elems))

    def __iadd__(self, other) -> "Array":
        return self.__complete_operation_inplace(other, lambda a, b: a + b)

    def __isub__(self, other) -> "Array":
        return self.__complete_operation_inplace(other, lambda a, b: a - b)

    def __itruediv__(self, other) -> "Array":
        return self.__complete_operation_inplace(other, lambda a, b: a / b)

    def __ifloordiv__(self, other) -> "Array":
        return self.__complete_operation_inplace(other, lambda a, b: a // b)

    def __imul__(self, other) -> "Array":
        return self.__complete_operation_inplace(other, lambda a, b: a * b)

    def __imod__(self, other) -> "Array":
        return self.__complete_operation_inplace(other, lambda a, b: a % b)

    def __iand__(self, other) -> "Array":
        return self.__complete_operation_inplace(other, lambda a, b: a & b)

    def __ior__(self, other) -> "Array":
        return self.__complete_operation_inplace(other, lambda a, b: a | b)

    def __ixor__(self, other) -> "Array":
        return self.__complete_operation_inplace(other, lambda a, b: a ^ b)

    def __irshift__(self, other) -> "Array":
        return self.__complete_operation_inplace(other, lambda a, b: a >> b)

    def __ilshift__(self, other) -> "Array":
        return self.__complete_operation_inplace(other, lambda a, b: a << b)

    def __ipow__(self, other) -> "Array":
        return self.__complete_operation_inplace(other, lambda a, b: a**b)

    def __imatmul__(self, other: Any) -> "Array":
        return self.__complete_operation_inplace(other, lambda a, b: a @ b)

    def __abs__(self) -> "Array":
        return self.apply_function(abs)

    def __trunc__(self) -> "Array":
        return self.apply_function(math.trunc)

    def __floor__(self) -> "Array":
        return self.apply_function(math.floor)

    def __ceil__(self) -> "Array":
        return self.apply_function(math.ceil)

    def __round__(self) -> "Array":
        return self.apply_function(round)

    def __divmod__(self, other) -> "Array":
        return self.__complete_operation(other, divmod)

    def __rdivmod__(self, other) -> "Array":
        return self.__complete_operation(other, divmod)

    def choose_from_sequence(self, other: Sequence[Any]) -> "Array":
        """Choose elements of a sequence based on elements in this sequence.

        Raises IndexError if any index is invalid."""
        return [other[i] for i in self.__elems]

    def get_mask(self, mask: Iterable[bool]) -> "Array":
        """Given an Array object and an Iterable[bool], return an Array which contains all
        the elements of the initial Array where `mask` is True."""
        return Array([b for a, b in zip(mask, self.__elems) if a])

    def filter(self, func: Callable) -> "Array":
        """Return an Array with the elements which pass the `func` filter."""
        return Array([i for i in self.__elems if func(i)])

    def join(self, other: "Array") -> "Array":
        self.__elems += other.__elems
        return self

    def update(self, other: "Array") -> "Array":
        """Replace own values with each non-falsy value in the other array"""
        self.__elems = [b or a for a, b in zip(self.__elems, other.__elems)]
        return self

    def update_with_mask(self, other: "Array", mask: Sequence[bool]) -> "Array":
        """
        Replace own values with values of the other array where `mask` is True.
        ```
        a = Array([1,2,3,4,6,7,9,12])
        b = a.get_mask(a%3==0) # mask: [[0, 0, 1, 0, 1, 0, 1, 1]]
        b*=3                   # b = [[9, 18, 27, 36]]
        a.update_with_mask(b,a%3==0)
        print(a)
        ```
        Output: `[[1, 2, 9, 4, 18, 7, 27, 36]]`
        """
        p = 0
        for ind, i in enumerate(mask):
            if not i:
                continue
            self.__elems[ind] = other.__elems[p]
            p += 1
        return self

    def function_with_filter_inplace(
        self, filterfunc, func
    ) -> "Array":
        """Apply a single argument function to all elements in place,
        where filter function returns True."""
        for i, v in enumerate(self):
            if filterfunc(v):
                self[i] = func(v)
        return self

    def function_with_filter(
        self, filterfunc, func
    ) -> "Array":
        """Apply a single argument function to all elements and write result to a new Array,
        where filter function returns True, otherwise keep the old value."""
        a = Array(self)
        return a.function_with_filter_inplace(filterfunc, func)

    def function_with_mask_inplace(
        self, mask: Sequence[bool], func
    ) -> "Array":
        """Apply a single argument function to all elements in place, where mask is True."""
        self.__elems = [func(self[i]) if v else self[i] for i, v in enumerate(mask)]
        return self

    def function_with_mask(
        self, mask: Sequence[bool], func
    ) -> "Array":
        """Apply a single argument function to all elements and write result to a new Array,
        where mask is True, otherwise keep the old value."""
        return Array([func(self[i]) if v else self[i] for i, v in enumerate(mask)])

class Series:
    """Series to replace pandas because it just refuses to work now?? emergency fix"""
    def __init__(self, l: dict | None = None):
        self.__elems: dict = dict(l) if l is not None else {}
    def append(self,k,e):
        self.__elems.update({k:e})
    def extend(self,arr2):
        self.__elems.update(arr2)

    def __complete_operation(self, other, func: Callable) -> "Series":
        """If the second argument to an operation is an Series, 
        perform the operation on pairs of elements of start Series.

        If it is NOT an Series, perform the operation on each element 
        of the Series with the other as second argument.
        """
        if isinstance(other, (Series,dict)):
            return Series({k:func(self.__elems[k],other.__elems[k]) for k in self.__elems.keys()})
        return Series({k:func(self.__elems[k],other) for k in self.__elems.keys()})

    def __complete_operation_inplace(self, other, func: Callable) -> "Series":
        if isinstance(other, (Series,dict)):
            self.__elems = {k:func(self.__elems[k],other.__elems[k]) for k in self.__elems.keys()}
            return self
        self.__elems = {k:func(self.__elems[k],other) for k in self.__elems.keys()}
        return self

    def __add__(self, other) -> "Series":
        return self.__complete_operation(other, lambda a, b: a + b)

    def __sub__(self, other) -> "Series":
        return self.__complete_operation(other, lambda a, b: a - b)

    def __truediv__(self, other) -> "Series":
        return self.__complete_operation(other, lambda a, b: a / b)

    def __floordiv__(self, other) -> "Series":
        return self.__complete_operation(other, lambda a, b: a // b)

    def __mul__(self, other) -> "Series":
        return self.__complete_operation(other, lambda a, b: a * b)

    def __eq__(self, other) -> "Series":
        return self.__complete_operation(other, lambda a, b: a == b)

    def __ne__(self, other) -> "Series":
        return self.__complete_operation(other, lambda a, b: a != b)

    def __lt__(self, other) -> "Series":
        return self.__complete_operation(other, lambda a, b: a < b)

    def __gt__(self, other) -> "Series":
        return self.__complete_operation(other, lambda a, b: a > b)

    def __ge__(self, other) -> "Series":
        return self.__complete_operation(other, lambda a, b: a >= b)

    def __le__(self, other) -> "Series":
        return self.__complete_operation(other, lambda a, b: a <= b)

    def __mod__(self, other) -> "Series":
        return self.__complete_operation(other, lambda a, b: a % b)

    def __and__(self, other) -> "Series":
        return self.__complete_operation(other, lambda a, b: a & b)

    def __or__(self, other) -> "Series":
        return self.__complete_operation(other, lambda a, b: a | b)

    def __xor__(self, other) -> "Series":
        return self.__complete_operation(other, lambda a, b: a ^ b)

    def __rshift__(self, other) -> "Series":
        return self.__complete_operation(other, lambda a, b: a >> b)

    def __lshift__(self, other) -> "Series":
        return self.__complete_operation(other, lambda a, b: a << b)

    def __pow__(self, other) -> "Series":
        return self.__complete_operation(other, lambda a, b: a**b)

    def __matmul__(self, other: Any) -> "Series":
        return self.__complete_operation(other, lambda a, b: a @ b)

    def __radd__(self, other: Any) -> "Series":
        return self.__complete_operation(other, lambda a, b: b + a)

    def __rsub__(self, other: Any) -> "Series":
        return self.__complete_operation(other, lambda a, b: b - a)

    def __rtruediv__(self, other: Any) -> "Series":
        return self.__complete_operation(other, lambda a, b: b / a)

    def __rfloordiv__(self, other: Any) -> "Series":
        return self.__complete_operation(other, lambda a, b: b // a)

    def __rmul__(self, other: Any) -> "Series":
        return self.__complete_operation(other, lambda a, b: b * a)

    def __rmod__(self, other: Any) -> "Series":
        return self.__complete_operation(other, lambda a, b: b % a)

    def __rand__(self, other: Any) -> "Series":
        return self.__complete_operation(other, lambda a, b: b & a)

    def __ror__(self, other: Any) -> "Series":
        return self.__complete_operation(other, lambda a, b: b | a)

    def __rxor__(self, other: Any) -> "Series":
        return self.__complete_operation(other, lambda a, b: b ^ a)

    def __rrshift__(self, other: Any) -> "Series":
        return self.__complete_operation(other, lambda a, b: b >> a)

    def __rlshift__(self, other: Any) -> "Series":
        return self.__complete_operation(other, lambda a, b: b << a)

    def __rpow__(self, other: Any) -> "Series":
        return self.__complete_operation(other, lambda a, b: b**a)

    def __rmatmul__(self, other: Any) -> "Series":
        return self.__complete_operation(other, lambda a, b: b @ a)

    def __call__(self, *args, **kwargs) -> "Series":
        return Series({k:i(*args, **kwargs) for k,i in self.__elems.items()})

    def __getitem__(self, index: int | Iterable[int]) -> "Array":
        if isinstance(index, Iterable):
            return Array([self.__elems[i] for i in index])
        return self.__elems[index]
    
    def equal(self, other: "Series") -> bool:
        """Given a second Series, check if all elements match,
        or given a single object, check if all elements are equal to the arg.

        Args: other ("Series" | T)

        Returns: bool
        """
        if isinstance(other, Series):
            if len(self.__elems)!=len(other.__elems):
                return False
            for i in self.__elems.keys():
                if i not in other.__elems or other.__elems[i]!=self.__elems[i]: return False
            return True
        for i in self.__elems.values():
            if i != other:
                return False
        return True

    def __repr__(self):
        return f"<{", ".join(map(repr,self.__elems.items()))}>"

    def __str__(self):
        return f"<{", ".join(map(repr,self.__elems.items()))}>"

    def __iter__(self):
        return iter(self.__elems)

    def __contains__(self, other) -> bool:
        return other in self.__elems.keys()

    def __setitem__(self, a: int, b) -> None:
        self.__elems[a] = b

    def __len__(self) -> int:
        return len(self.__elems)

    def apply_function_inplace(self, func: Callable) -> "Series":
        """Apply a single argument function to all elements in place."""
        self.__elems = {k:func(v) for k,v in self.__elems}
        return self

    def apply_function(self, func: Callable) -> "Series":
        """Apply a single argument function to all elements and write result to a new Array."""
        a = Series(self)
        return a.apply_function_inplace(func)

    def __neg__(self):
        self.__elems = {k:-v for k,v in self.__elems.items()}

    def __pos__(self):
        self.__elems = {k:+v for k,v in self.__elems.items()}

    def __invert__(self):
        self.__elems = {k:~v for k,v in self.__elems.items()}

    def __iadd__(self, other) -> "Series":
        return self.__complete_operation_inplace(other, lambda a, b: a + b)

    def __isub__(self, other) -> "Series":
        return self.__complete_operation_inplace(other, lambda a, b: a - b)

    def __itruediv__(self, other) -> "Series":
        return self.__complete_operation_inplace(other, lambda a, b: a / b)

    def __ifloordiv__(self, other) -> "Series":
        return self.__complete_operation_inplace(other, lambda a, b: a // b)

    def __imul__(self, other) -> "Series":
        return self.__complete_operation_inplace(other, lambda a, b: a * b)

    def __imod__(self, other) -> "Series":
        return self.__complete_operation_inplace(other, lambda a, b: a % b)

    def __iand__(self, other) -> "Series":
        return self.__complete_operation_inplace(other, lambda a, b: a & b)

    def __ior__(self, other) -> "Series":
        return self.__complete_operation_inplace(other, lambda a, b: a | b)

    def __ixor__(self, other) -> "Series":
        return self.__complete_operation_inplace(other, lambda a, b: a ^ b)

    def __irshift__(self, other) -> "Series":
        return self.__complete_operation_inplace(other, lambda a, b: a >> b)

    def __ilshift__(self, other) -> "Series":
        return self.__complete_operation_inplace(other, lambda a, b: a << b)

    def __ipow__(self, other) -> "Series":
        return self.__complete_operation_inplace(other, lambda a, b: a**b)

    def __imatmul__(self, other: Any) -> "Series":
        return self.__complete_operation_inplace(other, lambda a, b: a @ b)

    def __abs__(self) -> "Series":
        return self.apply_function(abs)

    def __trunc__(self) -> "Series":
        return self.apply_function(math.trunc)

    def __floor__(self) -> "Series":
        return self.apply_function(math.floor)

    def __ceil__(self) -> "Series":
        return self.apply_function(math.ceil)

    def __round__(self) -> "Series":
        return self.apply_function(round)

    def __divmod__(self, other) -> "Series":
        return self.__complete_operation(other, divmod)

    def __rdivmod__(self, other) -> "Series":
        return self.__complete_operation(other, divmod)
if __name__ == "__main__":
    a = Series({"a":1,"b":2})
    print(a+1)
