# EOSSDK fire method carve (Stage 76)

- DLL: `C:\Program Files\Epic Games\Fortnite\FortniteGame\Binaries\Win64\EOSSDK-Win64-Shipping.dll`
- ImageBase: `0x180000000`
- Fire method VA: `0x180a12200` (subject vtable slot `0xa0`)
- Scan size: `0x800` bytes
- Instructions decoded: **624** (2048 bytes)
- Callback invocations (call sites `[reg+0x18]`): **1**
- Stride-0x28 insns: **1**
- Back-edges: **3**
- CallbackInfo base register: **`rax`**
- CallbackInfo offsets written: **4** / 5
- Null-safety check sites: **1**

## 1. Full disassembly (prolog -> body -> RET)

```
0x180a12200:	push	rbp
0x180a12202:	push	rbx
0x180a12203:	push	rsi
0x180a12204:	push	rdi
0x180a12205:	push	r12
0x180a12207:	push	r13
0x180a12209:	push	r14
0x180a1220b:	push	r15
0x180a1220d:	mov	rbp, rsp
0x180a12210:	sub	rsp, 0x78
0x180a12214:	mov	rax, qword ptr [rdx]
0x180a12217:	mov	r12, rdx
0x180a1221a:	mov	qword ptr [rbp - 0x28], rax
0x180a1221e:	mov	r13, rcx
0x180a12221:	mov	rax, qword ptr [rdx + 8]
0x180a12225:	mov	qword ptr [rbp - 0x20], rax
0x180a12229:	test	rax, rax
0x180a1222c:	je	0x180a12232
0x180a1222e:	lock inc	dword ptr [rax + 8]
0x180a12232:	lea	rdx, [rbp - 0x28]
0x180a12236:	call	0x1809dc3f0
0x180a1223b:	mov	rdi, qword ptr [r12 + 8]
0x180a12240:	mov	rbx, qword ptr [r12]
0x180a12244:	test	rdi, rdi
0x180a12247:	je	0x180a1224d
0x180a12249:	lock inc	dword ptr [rdi + 8]
0x180a1224d:	mov	ecx, dword ptr [rip + 0x22c4aa9]
0x180a12253:	mov	rax, qword ptr gs:[0x58]
0x180a1225c:	mov	edx, 0x34
0x180a12261:	mov	rax, qword ptr [rax + rcx*8]
0x180a12265:	mov	eax, dword ptr [rdx + rax]
0x180a12268:	cmp	dword ptr [rip + 0x22c4abe], eax
0x180a1226e:	jg	0x180a12668
0x180a12274:	lea	rdx, [rbp - 0x48]
0x180a12278:	mov	esi, 0xffffffff
0x180a1227d:	mov	rcx, rbx
0x180a12280:	test	rdi, rdi
0x180a12283:	je	0x180a122c2
0x180a12285:	lock inc	dword ptr [rdi + 8]
0x180a12289:	mov	rax, qword ptr [rbx]
0x180a1228c:	call	qword ptr [rax + 0x328]
0x180a12292:	mov	eax, esi
0x180a12294:	lock xadd	dword ptr [rdi + 8], eax
0x180a12299:	cmp	eax, 1
0x180a1229c:	jne	0x180a122cb
0x180a1229e:	mov	rax, qword ptr [rdi]
0x180a122a1:	mov	rcx, rdi
0x180a122a4:	call	qword ptr [rax]
0x180a122a6:	mov	eax, esi
0x180a122a8:	lock xadd	dword ptr [rdi + 0xc], eax
0x180a122ad:	cmp	eax, 1
0x180a122b0:	jne	0x180a122cb
0x180a122b2:	mov	rax, qword ptr [rdi]
0x180a122b5:	mov	edx, 1
0x180a122ba:	mov	rcx, rdi
0x180a122bd:	call	qword ptr [rax + 8]
0x180a122c0:	jmp	0x180a122cb
0x180a122c2:	mov	rax, qword ptr [rbx]
0x180a122c5:	call	qword ptr [rax + 0x328]
0x180a122cb:	mov	rcx, qword ptr [rbp - 0x48]
0x180a122cf:	lea	rdx, [rbp - 0x28]
0x180a122d3:	mov	r8d, dword ptr [rip + 0x22c4a9e]
0x180a122da:	mov	rax, qword ptr [rcx]
0x180a122dd:	call	qword ptr [rax + 0x20]
0x180a122e0:	mov	r15, qword ptr [rbp - 0x28]
0x180a122e4:	xor	r14d, r14d
0x180a122e7:	test	r15, r15
0x180a122ea:	je	0x180a123d7
0x180a122f0:	mov	rbx, qword ptr [rbp - 0x20]
0x180a122f4:	test	rbx, rbx
0x180a122f7:	je	0x180a1232f
0x180a122f9:	lock inc	dword ptr [rbx + 8]
0x180a122fd:	lock inc	dword ptr [rbx + 8]
0x180a12301:	mov	eax, esi
0x180a12303:	lock xadd	dword ptr [rbx + 8], eax
0x180a12308:	cmp	eax, 1
0x180a1230b:	jne	0x180a1232f
0x180a1230d:	mov	rax, qword ptr [rbx]
0x180a12310:	mov	rcx, rbx
0x180a12313:	call	qword ptr [rax]
0x180a12315:	mov	eax, esi
0x180a12317:	lock xadd	dword ptr [rbx + 0xc], eax
0x180a1231c:	cmp	eax, 1
0x180a1231f:	jne	0x180a1232f
0x180a12321:	mov	rax, qword ptr [rbx]
0x180a12324:	mov	edx, 1
0x180a12329:	mov	rcx, rbx
0x180a1232c:	call	qword ptr [rax + 8]
0x180a1232f:	mov	r14, qword ptr [rbp - 0x20]
0x180a12333:	test	r14, r14
0x180a12336:	je	0x180a12368
0x180a12338:	mov	eax, esi
0x180a1233a:	lock xadd	dword ptr [r14 + 8], eax
0x180a12340:	cmp	eax, 1
0x180a12343:	jne	0x180a12368
0x180a12345:	mov	rax, qword ptr [r14]
0x180a12348:	mov	rcx, r14
0x180a1234b:	call	qword ptr [rax]
0x180a1234d:	mov	eax, esi
0x180a1234f:	lock xadd	dword ptr [r14 + 0xc], eax
0x180a12355:	cmp	eax, 1
0x180a12358:	jne	0x180a12368
0x180a1235a:	mov	rax, qword ptr [r14]
0x180a1235d:	mov	edx, 1
0x180a12362:	mov	rcx, r14
0x180a12365:	call	qword ptr [rax + 8]
0x180a12368:	mov	r14, qword ptr [rbp - 0x40]
0x180a1236c:	test	r14, r14
0x180a1236f:	je	0x180a123a1
0x180a12371:	mov	eax, esi
0x180a12373:	lock xadd	dword ptr [r14 + 8], eax
0x180a12379:	cmp	eax, 1
0x180a1237c:	jne	0x180a123a1
0x180a1237e:	mov	rax, qword ptr [r14]
0x180a12381:	mov	rcx, r14
0x180a12384:	call	qword ptr [rax]
0x180a12386:	mov	eax, esi
0x180a12388:	lock xadd	dword ptr [r14 + 0xc], eax
0x180a1238e:	cmp	eax, 1
0x180a12391:	jne	0x180a123a1
0x180a12393:	mov	rax, qword ptr [r14]
0x180a12396:	mov	edx, 1
0x180a1239b:	mov	rcx, r14
0x180a1239e:	call	qword ptr [rax + 8]
0x180a123a1:	test	rdi, rdi
0x180a123a4:	je	0x180a12581
0x180a123aa:	mov	eax, esi
0x180a123ac:	lock xadd	dword ptr [rdi + 8], eax
0x180a123b1:	cmp	eax, 1
0x180a123b4:	jne	0x180a12581
0x180a123ba:	mov	rax, qword ptr [rdi]
0x180a123bd:	mov	rcx, rdi
0x180a123c0:	call	qword ptr [rax]
0x180a123c2:	mov	eax, esi
0x180a123c4:	lock xadd	dword ptr [rdi + 0xc], eax
0x180a123c9:	cmp	eax, 1
0x180a123cc:	je	0x180a12573
0x180a123d2:	jmp	0x180a12581
0x180a123d7:	mov	rcx, qword ptr [rip + 0x232f78a]
0x180a123de:	xor	r8d, r8d
0x180a123e1:	mov	edx, 0x38
0x180a123e6:	mov	rax, qword ptr [rcx]
0x180a123e9:	call	qword ptr [rax + 0x10]
0x180a123ec:	test	rax, rax
0x180a123ef:	je	0x180a12426
0x180a123f1:	mov	dword ptr [rax + 8], 1
0x180a123f8:	lea	rcx, [rip + 0x11a2e89]
0x180a123ff:	mov	qword ptr [rax], rcx
0x180a12402:	lea	rcx, [rip + 0x11a26a7]
0x180a12409:	mov	dword ptr [rax + 0xc], 1
0x180a12410:	mov	qword ptr [rax + 0x10], rcx
0x180a12414:	mov	qword ptr [rax + 0x18], r14
0x180a12418:	mov	qword ptr [rax + 0x20], r14
0x180a1241c:	mov	qword ptr [rax + 0x28], r14
0x180a12420:	mov	qword ptr [rax + 0x30], r14
0x180a12424:	jmp	0x180a12429
0x180a12426:	mov	rax, r14
0x180a12429:	lea	r8, [rax + 0x10]
0x180a1242d:	mov	qword ptr [rbp - 0x50], rax
0x180a12431:	mov	rdx, r8
0x180a12434:	mov	qword ptr [rbp - 0x58], r8
0x180a12438:	lea	rcx, [rbp - 0x58]
0x180a1243c:	call	0x1809dbef0
0x180a12441:	mov	rcx, qword ptr [rbp - 0x58]
0x180a12445:	mov	rax, qword ptr [rcx]
0x180a12448:	mov	qword ptr [rbp - 0x18], rbx
0x180a1244c:	mov	qword ptr [rbp - 0x10], rdi
0x180a12450:	test	rdi, rdi
0x180a12453:	je	0x180a12459
0x180a12455:	lock inc	dword ptr [rdi + 8]
0x180a12459:	lea	rdx, [rbp - 0x18]
0x180a1245d:	call	qword ptr [rax + 0x50]
0x180a12460:	mov	rax, qword ptr [rbp - 0x58]
0x180a12464:	mov	rcx, qword ptr [rbp - 0x48]
0x180a12468:	mov	r9, qword ptr [rcx]
0x180a1246b:	mov	qword ptr [rbp - 0x18], rax
0x180a1246f:	mov	rax, qword ptr [rbp - 0x50]
0x180a12473:	mov	qword ptr [rbp - 0x10], rax
0x180a12477:	test	rax, rax
0x180a1247a:	je	0x180a12480
0x180a1247c:	lock inc	dword ptr [rax + 8]
0x180a12480:	mov	edx, dword ptr [rip + 0x22c48f2]
0x180a12486:	lea	r8, [rbp - 0x18]
0x180a1248a:	call	qword ptr [r9 + 0x18]
0x180a1248e:	mov	r14, qword ptr [rbp - 0x50]
0x180a12492:	mov	r15, qword ptr [rbp - 0x58]
0x180a12496:	mov	rbx, r14
0x180a12499:	test	r14, r14
0x180a1249c:	je	0x180a124dc
0x180a1249e:	lock inc	dword ptr [r14 + 8]
0x180a124a3:	mov	r14, qword ptr [rbp - 0x50]
0x180a124a7:	test	r14, r14
0x180a124aa:	je	0x180a124dc
0x180a124ac:	mov	eax, esi
0x180a124ae:	lock xadd	dword ptr [r14 + 8], eax
0x180a124b4:	cmp	eax, 1
0x180a124b7:	jne	0x180a124dc
0x180a124b9:	mov	rax, qword ptr [r14]
0x180a124bc:	mov	rcx, r14
0x180a124bf:	call	qword ptr [rax]
0x180a124c1:	mov	eax, esi
0x180a124c3:	lock xadd	dword ptr [r14 + 0xc], eax
0x180a124c9:	cmp	eax, 1
0x180a124cc:	jne	0x180a124dc
0x180a124ce:	mov	rax, qword ptr [r14]
0x180a124d1:	mov	edx, 1
0x180a124d6:	mov	rcx, r14
0x180a124d9:	call	qword ptr [rax + 8]
0x180a124dc:	mov	r14, qword ptr [rbp - 0x20]
0x180a124e0:	test	r14, r14
0x180a124e3:	je	0x180a12515
0x180a124e5:	mov	eax, esi
0x180a124e7:	lock xadd	dword ptr [r14 + 8], eax
0x180a124ed:	cmp	eax, 1
0x180a124f0:	jne	0x180a12515
0x180a124f2:	mov	rax, qword ptr [r14]
0x180a124f5:	mov	rcx, r14
0x180a124f8:	call	qword ptr [rax]
0x180a124fa:	mov	eax, esi
0x180a124fc:	lock xadd	dword ptr [r14 + 0xc], eax
0x180a12502:	cmp	eax, 1
0x180a12505:	jne	0x180a12515
0x180a12507:	mov	rax, qword ptr [r14]
0x180a1250a:	mov	edx, 1
0x180a1250f:	mov	rcx, r14
0x180a12512:	call	qword ptr [rax + 8]
0x180a12515:	mov	r14, qword ptr [rbp - 0x40]
0x180a12519:	test	r14, r14
0x180a1251c:	je	0x180a1254e
0x180a1251e:	mov	eax, esi
0x180a12520:	lock xadd	dword ptr [r14 + 8], eax
0x180a12526:	cmp	eax, 1
0x180a12529:	jne	0x180a1254e
0x180a1252b:	mov	rax, qword ptr [r14]
0x180a1252e:	mov	rcx, r14
0x180a12531:	call	qword ptr [rax]
0x180a12533:	mov	eax, esi
0x180a12535:	lock xadd	dword ptr [r14 + 0xc], eax
0x180a1253b:	cmp	eax, 1
0x180a1253e:	jne	0x180a1254e
0x180a12540:	mov	rax, qword ptr [r14]
0x180a12543:	mov	edx, 1
0x180a12548:	mov	rcx, r14
0x180a1254b:	call	qword ptr [rax + 8]
0x180a1254e:	test	rdi, rdi
0x180a12551:	je	0x180a12581
0x180a12553:	mov	eax, esi
0x180a12555:	lock xadd	dword ptr [rdi + 8], eax
0x180a1255a:	cmp	eax, 1
0x180a1255d:	jne	0x180a12581
0x180a1255f:	mov	rax, qword ptr [rdi]
0x180a12562:	mov	rcx, rdi
0x180a12565:	call	qword ptr [rax]
0x180a12567:	mov	eax, esi
0x180a12569:	lock xadd	dword ptr [rdi + 0xc], eax
0x180a1256e:	cmp	eax, 1
0x180a12571:	jne	0x180a12581
0x180a12573:	mov	rax, qword ptr [rdi]
0x180a12576:	mov	edx, 1
0x180a1257b:	mov	rcx, rdi
0x180a1257e:	call	qword ptr [rax + 8]
0x180a12581:	mov	qword ptr [rbp - 0x38], r15
0x180a12585:	mov	rdi, rbx
0x180a12588:	mov	qword ptr [rbp - 0x30], rbx
0x180a1258c:	test	rbx, rbx
0x180a1258f:	je	0x180a12595
0x180a12591:	lock inc	dword ptr [rbx + 8]
0x180a12595:	lea	rax, [r13 + 0x28]
0x180a12599:	lea	rcx, [rbp - 0x38]
0x180a1259d:	cmp	rax, rcx
0x180a125a0:	je	0x180a125be
0x180a125a2:	lea	rcx, [r13 + 0x30]
0x180a125a6:	mov	qword ptr [rax], r15
0x180a125a9:	lea	rdx, [rbp - 0x30]
0x180a125ad:	mov	qword ptr [rbp - 0x38], 0
0x180a125b5:	call	0x180a1b990
0x180a125ba:	mov	rdi, qword ptr [rbp - 0x30]
0x180a125be:	test	rdi, rdi
0x180a125c1:	je	0x180a125f1
0x180a125c3:	mov	eax, esi
0x180a125c5:	lock xadd	dword ptr [rdi + 8], eax
0x180a125ca:	cmp	eax, 1
0x180a125cd:	jne	0x180a125f1
0x180a125cf:	mov	rax, qword ptr [rdi]
0x180a125d2:	mov	rcx, rdi
0x180a125d5:	call	qword ptr [rax]
0x180a125d7:	mov	eax, esi
0x180a125d9:	lock xadd	dword ptr [rdi + 0xc], eax
0x180a125de:	cmp	eax, 1
0x180a125e1:	jne	0x180a125f1
0x180a125e3:	mov	rax, qword ptr [rdi]
0x180a125e6:	mov	edx, 1
0x180a125eb:	mov	rcx, rdi
0x180a125ee:	call	qword ptr [rax + 8]
0x180a125f1:	test	rbx, rbx
0x180a125f4:	je	0x180a12624
0x180a125f6:	mov	eax, esi
0x180a125f8:	lock xadd	dword ptr [rbx + 8], eax
0x180a125fd:	cmp	eax, 1
0x180a12600:	jne	0x180a12624
0x180a12602:	mov	rax, qword ptr [rbx]
0x180a12605:	mov	rcx, rbx
0x180a12608:	call	qword ptr [rax]
0x180a1260a:	mov	eax, esi
0x180a1260c:	lock xadd	dword ptr [rbx + 0xc], eax
0x180a12611:	cmp	eax, 1
0x180a12614:	jne	0x180a12624
0x180a12616:	mov	rax, qword ptr [rbx]
0x180a12619:	mov	edx, 1
0x180a1261e:	mov	rcx, rbx
0x180a12621:	call	qword ptr [rax + 8]
0x180a12624:	mov	rbx, qword ptr [r12 + 8]
0x180a12629:	test	rbx, rbx
0x180a1262c:	je	0x180a12657
0x180a1262e:	mov	eax, esi
0x180a12630:	lock xadd	dword ptr [rbx + 8], eax
0x180a12635:	cmp	eax, 1
0x180a12638:	jne	0x180a12657
0x180a1263a:	mov	rax, qword ptr [rbx]
0x180a1263d:	mov	rcx, rbx
0x180a12640:	call	qword ptr [rax]
0x180a12642:	lock xadd	dword ptr [rbx + 0xc], esi
0x180a12647:	cmp	esi, 1
0x180a1264a:	jne	0x180a12657
0x180a1264c:	mov	rax, qword ptr [rbx]
0x180a1264f:	mov	edx, esi
0x180a12651:	mov	rcx, rbx
0x180a12654:	call	qword ptr [rax + 8]
0x180a12657:	add	rsp, 0x78
0x180a1265b:	pop	r15
0x180a1265d:	pop	r14
0x180a1265f:	pop	r13
0x180a12661:	pop	r12
0x180a12663:	pop	rdi
0x180a12664:	pop	rsi
0x180a12665:	pop	rbx
0x180a12666:	pop	rbp
0x180a12667:	ret	
0x180a12668:	lea	rcx, [rip + 0x22c46bd]
0x180a1266f:	call	0x181a6d160
0x180a12674:	cmp	dword ptr [rip + 0x22c46b1], -1
0x180a1267b:	jne	0x180a12274
0x180a12681:	mov	eax, dword ptr [rip + 0x22c4759]
0x180a12687:	lea	rcx, [rip + 0x22c469e]
0x180a1268e:	mov	dword ptr [rip + 0x22c46e4], eax
0x180a12694:	inc	eax
0x180a12696:	mov	dword ptr [rip + 0x22c4744], eax
0x180a1269c:	call	0x181a6d0f0
0x180a126a1:	jmp	0x180a12274
0x180a126a6:	int3	
0x180a126a7:	int3	
0x180a126a8:	int3	
0x180a126a9:	int3	
0x180a126aa:	int3	
0x180a126ab:	int3	
0x180a126ac:	int3	
0x180a126ad:	int3	
0x180a126ae:	int3	
0x180a126af:	int3	
0x180a126b0:	mov	qword ptr [rsp + 8], rbx
0x180a126b5:	push	rdi
0x180a126b6:	sub	rsp, 0x20
0x180a126ba:	mov	rbx, rcx
0x180a126bd:	mov	rdi, rdx
0x180a126c0:	mov	rcx, qword ptr [rcx + 0x28]
0x180a126c4:	mov	rax, qword ptr [rcx]
0x180a126c7:	call	qword ptr [rax + 0x48]
0x180a126ca:	lea	rdx, [rbx + 8]
0x180a126ce:	mov	rcx, rdi
0x180a126d1:	mov	rbx, qword ptr [rsp + 0x30]
0x180a126d6:	add	rsp, 0x20
0x180a126da:	pop	rdi
0x180a126db:	jmp	0x180a0e990
0x180a126e0:	push	rbx
0x180a126e2:	sub	rsp, 0x20
0x180a126e6:	add	rcx, -0x68
0x180a126ea:	mov	rbx, r8
0x180a126ed:	call	0x180a17af0
0x180a126f2:	mov	rbx, qword ptr [rbx + 8]
0x180a126f6:	test	rbx, rbx
0x180a126f9:	je	0x180a12733
0x180a126fb:	mov	qword ptr [rsp + 0x30], rdi
0x180a12700:	mov	edi, 0xffffffff
0x180a12705:	mov	eax, edi
0x180a12707:	lock xadd	dword ptr [rbx + 8], eax
0x180a1270c:	cmp	eax, 1
0x180a1270f:	jne	0x180a1272e
0x180a12711:	mov	rax, qword ptr [rbx]
0x180a12714:	mov	rcx, rbx
0x180a12717:	call	qword ptr [rax]
0x180a12719:	lock xadd	dword ptr [rbx + 0xc], edi
0x180a1271e:	cmp	edi, 1
0x180a12721:	jne	0x180a1272e
0x180a12723:	mov	rax, qword ptr [rbx]
0x180a12726:	mov	edx, edi
0x180a12728:	mov	rcx, rbx
0x180a1272b:	call	qword ptr [rax + 8]
0x180a1272e:	mov	rdi, qword ptr [rsp + 0x30]
0x180a12733:	add	rsp, 0x20
0x180a12737:	pop	rbx
0x180a12738:	ret	
0x180a12739:	int3	
0x180a1273a:	int3	
0x180a1273b:	int3	
0x180a1273c:	int3	
0x180a1273d:	int3	
0x180a1273e:	int3	
0x180a1273f:	int3	
0x180a12740:	push	rbx
0x180a12742:	push	rbp
0x180a12743:	push	rsi
0x180a12744:	push	rdi
0x180a12745:	push	r12
0x180a12747:	push	r13
0x180a12749:	push	r14
0x180a1274b:	push	r15
0x180a1274d:	sub	rsp, 0x58
0x180a12751:	cmp	qword ptr [rcx - 0x78], 0
0x180a12756:	mov	r15, r9
0x180a12759:	movzx	r12d, r8b
0x180a1275d:	mov	r13, rdx
0x180a12760:	mov	rbp, rcx
0x180a12763:	je	0x180a1294c
0x180a12769:	mov	rcx, qword ptr [rcx - 0x70]
0x180a1276d:	test	rcx, rcx
0x180a12770:	je	0x180a1294c
0x180a12776:	xor	edx, edx
0x180a12778:	xor	eax, eax
0x180a1277a:	lock cmpxchg	dword ptr [rcx + 8], edx
0x180a1277f:	test	eax, eax
0x180a12781:	jle	0x180a1294c
0x180a12787:	mov	rax, qword ptr [rbp - 0x78]
0x180a1278b:	mov	qword ptr [rsp + 0x40], rax
0x180a12790:	mov	rax, qword ptr [rbp - 0x70]
0x180a12794:	mov	qword ptr [rsp + 0x48], rax
0x180a12799:	test	rax, rax
0x180a1279c:	je	0x180a127a2
0x180a1279e:	lock inc	dword ptr [rax + 0xc]
0x180a127a2:	lea	rdx, [rsp + 0x40]
0x180a127a7:	lea	rcx, [rsp + 0x30]
0x180a127ac:	call	0x180a0ea40
0x180a127b1:	mov	rcx, qword ptr [rsp + 0x30]
0x180a127b6:	lea	rdx, [rsp + 0x40]
0x180a127bb:	mov	rax, qword ptr [rcx]
0x180a127be:	call	qword ptr [rax + 0x308]
0x180a127c4:	mov	rdi, qword ptr [rax + 8]
0x180a127c8:	mov	r14, qword ptr [rax]
0x180a127cb:	test	rdi, rdi
0x180a127ce:	je	0x180a127d4
0x180a127d0:	lock inc	dword ptr [rdi + 8]
0x180a127d4:	mov	rbx, qword ptr [rsp + 0x48]
0x180a127d9:	mov	esi, 0xffffffff
0x180a127de:	test	rbx, rbx
0x180a127e1:	je	0x180a12811
0x180a127e3:	mov	eax, esi
0x180a127e5:	lock xadd	dword ptr [rbx + 8], eax
0x180a127ea:	cmp	eax, 1
0x180a127ed:	jne	0x180a12811
0x180a127ef:	mov	rax, qword ptr [rbx]
0x180a127f2:	mov	rcx, rbx
0x180a127f5:	call	qword ptr [rax]
0x180a127f7:	mov	eax, esi
0x180a127f9:	lock xadd	dword ptr [rbx + 0xc], eax
0x180a127fe:	cmp	eax, 1
0x180a12801:	jne	0x180a12811
0x180a12803:	mov	rax, qword ptr [rbx]
0x180a12806:	mov	edx, 1
0x180a1280b:	mov	rcx, rbx
0x180a1280e:	call	qword ptr [rax + 8]
0x180a12811:	test	r14, r14
0x180a12814:	je	0x180a128e6
0x180a1281a:	mov	rax, qword ptr [rbp - 0x1c8]
0x180a12821:	lea	rdx, [rsp + 0x40]
0x180a12826:	mov	rbx, qword ptr [r14]
0x180a12829:	movsxd	rcx, dword ptr [rax + 4]
0x180a1282d:	add	rcx, -0x1c8
0x180a12834:	add	rcx, rbp
0x180a12837:	mov	rax, qword ptr [rcx]
0x180a1283a:	call	qword ptr [rax + 0x40]
0x180a1283d:	movzx	r9d, r12b
0x180a12841:	mov	qword ptr [rsp + 0x20], r15
0x180a12846:	mov	rdx, rax
0x180a12849:	mov	r8, r13
0x180a1284c:	mov	rcx, r14
0x180a1284f:	call	qword ptr [rbx + 8]
0x180a12852:	mov	rdx, qword ptr [rsp + 0x40]
0x180a12857:	movzx	ebp, al
0x180a1285a:	test	rdx, rdx
0x180a1285d:	je	0x180a1287a
0x180a1285f:	mov	rcx, qword ptr [rip + 0x232f302]
0x180a12866:	test	rcx, rcx
0x180a12869:	jne	0x180a12874
0x180a1286b:	mov	r8, qword ptr [rcx]
0x180a1286e:	call	qword ptr [r8 + 0x30]
0x180a12872:	jmp	0x180a1287a
0x180a12874:	mov	rax, qword ptr [rcx]
0x180a12877:	call	qword ptr [rax + 0x30]
0x180a1287a:	test	rdi, rdi
0x180a1287d:	je	0x180a128ad
0x180a1287f:	mov	eax, esi
0x180a12881:	lock xadd	dword ptr [rdi + 8], eax
0x180a12886:	cmp	eax, 1
0x180a12889:	jne	0x180a128ad
0x180a1288b:	mov	rax, qword ptr [rdi]
0x180a1288e:	mov	rcx, rdi
0x180a12891:	call	qword ptr [rax]
0x180a12893:	mov	eax, esi
0x180a12895:	lock xadd	dword ptr [rdi + 0xc], eax
0x180a1289a:	cmp	eax, 1
0x180a1289d:	jne	0x180a128ad
0x180a1289f:	mov	rax, qword ptr [rdi]
0x180a128a2:	mov	edx, 1
0x180a128a7:	mov	rcx, rdi
0x180a128aa:	call	qword ptr [rax + 8]
0x180a128ad:	mov	rbx, qword ptr [rsp + 0x38]
0x180a128b2:	test	rbx, rbx
0x180a128b5:	je	0x180a128e0
0x180a128b7:	mov	eax, esi
0x180a128b9:	lock xadd	dword ptr [rbx + 8], eax
0x180a128be:	cmp	eax, 1
0x180a128c1:	jne	0x180a128e0
0x180a128c3:	mov	rax, qword ptr [rbx]
0x180a128c6:	mov	rcx, rbx
0x180a128c9:	call	qword ptr [rax]
0x180a128cb:	lock xadd	dword ptr [rbx + 0xc], esi
0x180a128d0:	cmp	esi, 1
0x180a128d3:	jne	0x180a128e0
0x180a128d5:	mov	rax, qword ptr [rbx]
0x180a128d8:	mov	edx, esi
0x180a128da:	mov	rcx, rbx
0x180a128dd:	call	qword ptr [rax + 8]
0x180a128e0:	movzx	eax, bpl
0x180a128e4:	jmp	0x180a1294e
0x180a128e6:	test	rdi, rdi
0x180a128e9:	je	0x180a12919
0x180a128eb:	mov	eax, esi
0x180a128ed:	lock xadd	dword ptr [rdi + 8], eax
0x180a128f2:	cmp	eax, 1
0x180a128f5:	jne	0x180a12919
0x180a128f7:	mov	rax, qword ptr [rdi]
0x180a128fa:	mov	rcx, rdi
0x180a128fd:	call	qword ptr [rax]
0x180a128ff:	mov	eax, esi
0x180a12901:	lock xadd	dword ptr [rdi + 0xc], eax
0x180a12906:	cmp	eax, 1
0x180a12909:	jne	0x180a12919
0x180a1290b:	mov	rax, qword ptr [rdi]
0x180a1290e:	mov	edx, 1
0x180a12913:	mov	rcx, rdi
0x180a12916:	call	qword ptr [rax + 8]
0x180a12919:	mov	rbx, qword ptr [rsp + 0x38]
0x180a1291e:	test	rbx, rbx
0x180a12921:	je	0x180a1294c
0x180a12923:	mov	eax, esi
0x180a12925:	lock xadd	dword ptr [rbx + 8], eax
0x180a1292a:	cmp	eax, 1
0x180a1292d:	jne	0x180a1294c
0x180a1292f:	mov	rax, qword ptr [rbx]
0x180a12932:	mov	rcx, rbx
0x180a12935:	call	qword ptr [rax]
0x180a12937:	lock xadd	dword ptr [rbx + 0xc], esi
0x180a1293c:	cmp	esi, 1
0x180a1293f:	jne	0x180a1294c
0x180a12941:	mov	rax, qword ptr [rbx]
0x180a12944:	mov	edx, esi
0x180a12946:	mov	rcx, rbx
0x180a12949:	call	qword ptr [rax + 8]
0x180a1294c:	xor	al, al
0x180a1294e:	add	rsp, 0x58
0x180a12952:	pop	r15
0x180a12954:	pop	r14
0x180a12956:	pop	r13
0x180a12958:	pop	r12
0x180a1295a:	pop	rdi
0x180a1295b:	pop	rsi
0x180a1295c:	pop	rbp
0x180a1295d:	pop	rbx
0x180a1295e:	ret	
0x180a1295f:	int3	
0x180a12960:	push	rbx
0x180a12962:	push	rbp
0x180a12963:	push	rsi
0x180a12964:	push	rdi
0x180a12965:	push	r12
0x180a12967:	push	r14
0x180a12969:	push	r15
0x180a1296b:	sub	rsp, 0x40
0x180a1296f:	cmp	qword ptr [rcx - 0x78], 0
0x180a12974:	movzx	r15d, r8b
0x180a12978:	mov	r12, rdx
0x180a1297b:	mov	rbp, rcx
0x180a1297e:	je	0x180a12b6e
0x180a12984:	mov	rcx, qword ptr [rcx - 0x70]
0x180a12988:	test	rcx, rcx
0x180a1298b:	je	0x180a12b6e
0x180a12991:	xor	edx, edx
0x180a12993:	xor	eax, eax
0x180a12995:	lock cmpxchg	dword ptr [rcx + 8], edx
0x180a1299a:	test	eax, eax
0x180a1299c:	jle	0x180a12b6e
0x180a129a2:	mov	rax, qword ptr [rbp - 0x78]
0x180a129a6:	mov	qword ptr [rsp + 0x30], rax
0x180a129ab:	mov	rax, qword ptr [rbp - 0x70]
0x180a129af:	mov	qword ptr [rsp + 0x38], rax
0x180a129b4:	test	rax, rax
0x180a129b7:	je	0x180a129bd
0x180a129b9:	lock inc	dword ptr [rax + 0xc]
0x180a129bd:	lea	rdx, [rsp + 0x30]
0x180a129c2:	lea	rcx, [rsp + 0x20]
0x180a129c7:	call	0x180a0ea40
0x180a129cc:	mov	rcx, qword ptr [rsp + 0x20]
0x180a129d1:	lea	rdx, [rsp + 0x30]
0x180a129d6:	mov	rax, qword ptr [rcx]
0x180a129d9:	call	qword ptr [rax + 0x308]
0x180a129df:	mov	rdi, qword ptr [rax + 8]
0x180a129e3:	mov	r14, qword ptr [rax]
0x180a129e6:	test	rdi, rdi
0x180a129e9:	je	0x180a129ef
0x180a129eb:	lock inc	dword ptr [rdi + 8]
0x180a129ef:	mov	rbx, qword ptr [rsp + 0x38]
0x180a129f4:	mov	esi, 0xffffffff
0x180a129f9:	test	rbx, rbx
0x180a129fc:	je	0x180a12a2c
0x180a129fe:	mov	eax, esi
```

## 2. Prolog + frame

```
0x180a12200:	push	rbp
0x180a12202:	push	rbx
0x180a12203:	push	rsi
0x180a12204:	push	rdi
0x180a12205:	push	r12
0x180a12207:	push	r13
0x180a12209:	push	r14
0x180a1220b:	push	r15
```

Prolog bytes: 13

## 3. Holder-list iteration

- Iteration bounds: **[subject+head_off .. subject+tail_off) stride=0x28**
- Subject (`this*`) arrives in `rcx` on method entry.
- Head/tail loads from `[rcx + small_disp]`:

| va | dst reg | base | disp | insn |
|----|---------|------|------|------|

- Stride-0x28 advance instructions:

| va | reg | insn |
|----|-----|------|
| `0x180a12595` | rax | `lea rax, [r13 + 0x28]` |

- Back-edges (loop close):

| va | target | insn |
|----|--------|------|
| `0x180a1267b` | `0x180a12274` | `jne 0x180a12274` |
| `0x180a126a1` | `0x180a12274` | `jmp 0x180a12274` |
| `0x180a126db` | `0x180a0e990` | `jmp 0x180a0e990` |

## 4. `call qword ptr [reg+0x18]` invocation sites

| va | base reg | insn |
|----|----------|------|
| `0x180a1248a` | r9 | `call qword ptr [r9 + 0x18]` |

## 5. CallbackInfo struct build

Base register: **`rax`** (frame slot holding the 0x20-byte CallbackInfo)

```c
struct EOS_AntiCheatCommon_OnClientActionRequiredCallbackInfo {
    void*       ClientData;                // +0x00
    void*       ClientHandle;              // +0x08
    int         ClientAction;              // +0x10  (u32 enum)
    int         ActionReasonCode;          // +0x14  (u32 enum)
    const char* ActionReasonDetailsString; // +0x18
};
```

Observed writes:

| offset | field | size | src | write VA | insn |
|--------|-------|------|-----|----------|------|
| `0x0` | ClientData | 8 | reg rcx | `0x180a123ff` | `mov qword ptr [rax], rcx` |
| `0x0` | ClientData | 8 | reg r15 | `0x180a125a6` | `mov qword ptr [rax], r15` |
| `0x8` | ClientHandle | 4 | imm 0x1 | `0x180a123f1` | `mov dword ptr [rax + 8], 1` |
| `0x10` | ClientAction | 8 | reg rcx | `0x180a12410` | `mov qword ptr [rax + 0x10], rcx` |
| `0x18` | ActionReasonDetails | 8 | reg r14 | `0x180a12414` | `mov qword ptr [rax + 0x18], r14` |

Coverage:

| offset | field | status |
|--------|-------|--------|
| `0x0` | ClientData | present |
| `0x8` | ClientHandle | present |
| `0x10` | ClientAction | present |
| `0x14` | ActionReasonCode | missing |
| `0x18` | ActionReasonDetails | present |

## 6. Upstream source of ClientAction / ActionReasonCode

ClientAction (+0x10):

| via reg | prev writer | insn |
|---------|-------------|------|
| rcx | <none found in-fn> | - |

ActionReasonCode (+0x14):

| via reg | prev writer | insn |
|---------|-------------|------|

Interpretation: when no in-function writer is found for the register used to
populate ClientAction/ActionReasonCode, the value arrives as an *argument* to
the fire method itself.  Under Windows x64 calling convention the fire method
signature is:

```c
void Subject::Fire(this* /*rcx*/, EOS_HANDLE ClientHandle /*rdx*/,
                   int32 ClientAction /*r8d*/, int32 ActionReasonCode /*r9d*/,
                   const char* ActionReasonDetailsString /*[rsp+0x28]*/);
```

so `r8d` / `r9d` are the upstream providers of Action / Reason, and the upstream
caller (the EOS_AntiCheatServer ingest path) is responsible for setting those
enums before invoking slot 0xa0 of the subject vtable.

## 7. Null-safety handling

The call-site is guarded by a null-check that skips the invoke when the
holder's callback pointer (or the holder itself) is zero:

| call VA | test insn | branch insn | branch target |
|---------|-----------|-------------|---------------|
| `0x180a1248a` | `test rax, rax` (`0x180a12477`) | `je 0x180a12480` | `0x180a12480` |

## 8. Loop iteration pattern summary

Carve-time observation: the function at `0x180a12200` does **NOT** contain an
inline holder-iteration loop over `[subject.head, subject.tail)`.  Breakdown of
the observed control-flow:

- The only `call qword ptr [reg+0x18]` is the virtual dispatch
  `call qword ptr [r9+0x18]` at `0x180a1248a`, where
  `r9 = qword ptr [rcx]` is the holder's vtable (loaded one insn earlier at
  `0x180a12468`: `mov r9, qword ptr [rcx]`).  So the dispatch is a *virtual*
  call via **holder vtable slot `0x18/8 = 3`**, not a raw function pointer at
  `holder+0x18`.
- The three back-edges detected (`jne 0x180a12274`, `jmp 0x180a12274`,
  `jmp 0x180a0e990`) are the tail of the function (post first-RET).  The
  first two re-enter the main body at `0x180a12274` from a cold TLS-logging
  singleton-init path (compare `[rip+...], -1` + init + `jmp`).  They are
  **not** loop back-edges in the holder-iteration sense.
- The `lea rax, [r13+0x28]` at `0x180a12595` uses `r13 = original rcx (this
  subject)`.  `[r13+0x28]` is a *subject member* (the holder-list head or
  similar).  It is **not** an iterator advance: the destination `rax` is then
  compared against `rcx = lea [rbp-0x38]` (a local) and used as the
  destination of a construct-into-member call to `0x180a1b990`.

Conclusion: this method fires **one** callback per invocation, not a loop over
holders.  The 36-subject (Stage 61: 38 sites) fan-out comes from the *caller*
iterating over each subject and invoking slot `0xa0` of its vtable once per
holder enqueue path, not from an in-function loop.

Expected textbook per-holder fire structure (for comparison):
```
mov  iter, [this + head_off]        ; subject.head
mov  end,  [this + tail_off]        ; subject.tail
cmp  iter, end
jae  .done                          ; skip loop on empty list
.loop:
    ; build CallbackInfo on the stack frame (writes at +0x00..+0x18)
    mov  rcx, iter                  ; holder* in rcx
    call qword ptr [rcx + 0x18]     ; invoke user callback
    add  iter, 0x28                 ; advance by holder stride
    cmp  iter, end
    jne  .loop
.done:
    ret
```

Observed call sites in function: **1** (one virtual
dispatch at `0x180a1248a` via `[r9+0x18]`).  Per fire pass the method invokes
the callback **exactly once**.  Fan-out to all 36 subjects happens at the
caller level: upstream iterates subject instances (there are 38 known subject
sites from Stage 61 / `EOSSDK_38_SUBJECT_SITES.md`) and calls this method on
each matching one.  Holder-stride `0x28` is the known holder
record width but is *not consumed* inside this fire body.

## 9. Summary deltas vs task premise

| premise | observed | note |
|---------|----------|------|
| in-function loop over `[head, tail)` stride 0x28 | **absent** | function fires one callback, upstream iterates |
| `call qword ptr [rcx+0x18]` (raw fn pointer) | `call qword ptr [r9+0x18]` with `r9 = [rcx]` | virtual via holder vtable slot 3 |
| 36 callbacks per fire | **1** callback per invocation | 36/38 comes from per-subject outer loop |
| CallbackInfo struct build at +0,+8,+0x10,+0x14,+0x18 | 4 offsets touched; `+0x14` not observed; +0x10/+0x18 are the only clear struct writes carrying the user-visible payload | the function also runs a smart-pointer refcount dance using the same stack slots |
| null-safety `test rax,rax; jz skip_call` guard | 1 `test rax,rax; je` nearby, but it skips **into** the pre-call setup rather than *past* the call | the actual null-safety comes from the smart-pointer invariant: `[rbp-0x50]` is guaranteed non-null via the fall-through branch at `0x180a123d7` which allocates a sentinel if `r15 == 0` |
