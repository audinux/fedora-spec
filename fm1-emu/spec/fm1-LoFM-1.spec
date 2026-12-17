# Status: active
# Tag: Synthesizer, Firmware
# Type: FM1
# Category: Synthesizer
# fm1-LoFM-1.webp

Name: fm1-LoFM-1
Version: 0.4.0
Release: 1%{?dist}
Summary: A lofi record player. A small band plays a tune onto a worn record, with soft drums and a bass behind. The knobs are filter, wobble, dust and chop; the keys cut the record up. Thirty-two records from the record store, or write your own. New in 0.4.0: the covers move, and one record is in five.
License: GPL-3.0
URL: https://github.com/stephencummins/fm1-lofm
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/lofm1-0.4.0.fwsc

%description
A lofi record player. A small band plays a tune onto a worn record, with soft drums and a bass behind. The knobs are filter, wobble, dust and chop; the keys cut the record up. Thirty-two records from the record store, or write your own. New in 0.4.0: the covers move, and one record is in five.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Thu Dec 17 2026 Yann Collette <ycollette.nospam@free.fr> - 0.4.0-1
- update to Thu Dec 17 2026-1