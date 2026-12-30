# Status: active
# Tag: Firmware, Other
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Flyfish.webp

Name: fm1-Flyfish
Version: 1.1.1
Release: 1.fc4974e%{?dist}
Summary: One piece on the FM-1: Chopin's Etude in C major, Op. 10 No. 1, on a sampled Steinway D. Flyfish plays it and lets you shape it, practise it and move it.
License: GPL-3.0
URL: https://github.com/delirioux/flyfish
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/flyfish-1.1.1-9abe2e8.fwsc

%description
One piece on the FM-1: Chopin's Etude in C major, Op. 10 No. 1, on a sampled Steinway D. Flyfish plays it and lets you shape it, practise it and move it.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.1.1-1.fc4974e
- update to Wed Dec 30 2026-1