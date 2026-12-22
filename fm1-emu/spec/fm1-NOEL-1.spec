# Status: active
# Tag: Firmware, Other
# Type: FM1
# Category: Synthesizer
# fm1-NOEL-1.webp

Name: fm1-NOEL-1
Version: 0.2.1
Release: 1%{?dist}
Summary: NOEL-1 plays twenty Christmas carols with melody and accompaniment. The melody lights up on the keys, so you can play along. Pick one of five sounds, from music box to chiptune, and set the tempo, key and echo while snow falls on the screen. Built on fm1-base with help from Claude.
License: MPL-2.0
URL: https://github.com/fabianv78/noel1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/noel1-0.2.1.fwsc

%description
NOEL-1 plays twenty Christmas carols with melody and accompaniment. The melody lights up on the keys, so you can play along. Pick one of five sounds, from music box to chiptune, and set the tempo, key and echo while snow falls on the screen. Built on fm1-base with help from Claude.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Tue Dec 22 2026 Yann Collette <ycollette.nospam@free.fr> - 0.2.1-1
- update to Tue Dec 22 2026-1