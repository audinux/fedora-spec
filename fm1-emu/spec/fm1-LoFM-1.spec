# Status: active
# Tag: Firmware, Other
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-LoFM-1.webp

Name: fm1-LoFM-1
Version: 0.6.0
Release: 1%{?dist}
Summary: A lofi record player. A small band plays a tune onto a worn record, with soft drums and a bass behind. The knobs are filter, wobble, dust and chop; the keys cut the record up. Eighty records in the store, or write your own. New in 0.6.0: a koto, a shamisen, a kokyu and a pair of congas.
License: GPL-3.0
URL: https://github.com/stephencummins/fm1-lofm
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/lofm1-0.6.0.fwsc

%description
A lofi record player. A small band plays a tune onto a worn record, with soft drums and a bass behind. The knobs are filter, wobble, dust and chop; the keys cut the record up. Eighty records in the store, or write your own. New in 0.6.0: a koto, a shamisen, a kokyu and a pair of congas.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.6.0-1
- update to Wed Dec 30 2026-1